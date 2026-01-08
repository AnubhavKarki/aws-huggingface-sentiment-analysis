# Hugging Face Project: Sentiment Analysis Using AWS SageMaker
import os
from sagemaker.huggingface import HuggingFaceModel

# 1. Set your SageMaker execution role
role = os.environ['AWS_ROLE_ARN']           # IAM Role

# 2. HuggingFace Model Configuration
hub = {
    'HF_MODEL_ID':'cardiffnlp/twitter-roberta-base-sentiment-latest',
    'HF_TASK':'text-classification'
}

# 3. Create HUggingFaceModel
huggingface_model = HuggingFaceModel(
    transformers_version='4.51.3',
    pytorch_version='2.6.0',
    py_version='py312',
	env=hub,
	role=role,
)

# 4. Deploy the model
predictor = huggingface_model.deploy(
    initial_instance_count=1,
    instance_type='ml.m5.xlarge',
)

# 5. Make a prediction
response = predictor.predict({
    "inputs": "I love chocolate cake."
})
print(response)

# 6. Clean up
predictor.delete_endpoint()