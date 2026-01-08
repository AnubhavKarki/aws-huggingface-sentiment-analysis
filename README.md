# Hugging Face Sentiment Analysis on AWS SageMaker

A complete end-to-end demonstration of deploying Hugging Face sentiment analysis models on AWS SageMaker with automated resource management.

## Project Overview

This implementation deploys the [`cardiffnlp/twitter-roberta-base-sentiment-latest`](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest) model for real-time text sentiment classification. The workflow handles model deployment, inference, and cleanup in a single streamlined process.

**Input Example:** `"I love chocolate cake."`  
**Output:** `[{"label": "POSITIVE", "score": 0.9998}]`

## Features Demonstrated

- Zero-configuration Hugging Face model deployment
- Serverless inference endpoints
- Automated resource cleanup
- PyTorch + Transformers integration
- Cost-optimized instance selection

## Quick Start Guide

### Prerequisites

1. AWS SageMaker Notebook or Studio instance
2. IAM role with SageMaker execution permissions
3. Environment variable: `export AWS_ROLE_ARN="your-role-arn"`

### 6-Step Workflow

1. **IAM Role Setup** - Uses environment variable for execution role
2. **Model Configuration** - Specifies HF model ID and task type
3. **Model Instantiation** - Creates SageMaker-compatible model with exact versions
4. **Endpoint Deployment** - Deploys to `ml.m5.xlarge` (cost-effective CPU)
5. **Real-time Inference** - Single text or batch predictions
6. **Resource Cleanup** - Deletes endpoint to prevent charges

## Technical Specifications

| Component | Specification |
|-----------|---------------|
| **Model** | Twitter RoBERTa (sentiment) |
| **Instance** | `ml.m5.xlarge` (4 vCPU, 16GB RAM) |
| **Transformers** | 4.51.3 |
| **PyTorch** | 2.6.0 |
| **Python** | 3.12 |
| **Deployment Time** | ~5 minutes |

## Cost Analysis

| Usage Pattern | Estimated Cost |
|---------------|----------------|
| Single test deployment | $0.10 |
| 1-hour inference | $0.23 |
| **Production optimized** | **$0.10 (with cleanup)** |

> **Pro Tip:** Always execute cleanup step to avoid ongoing endpoint charges.

## Customization Guide

### Alternative Models
```
HF_MODEL_ID: nlptown/bert-base-multilingual-uncased-sentiment
HF_MODEL_ID: distilbert-base-uncased-finetuned-sst-2-english
```

### Compute Options
```
ml.m5.xlarge    # CPU (recommended for testing)
ml.g5.xlarge    # GPU (high-throughput)
ml.c5.xlarge    # Cost-optimized CPU
```

### Scaling Configuration
- Multi-instance: `initial_instance_count=2`
- Auto-scaling: CloudWatch target tracking policies
- Batch transform jobs for bulk processing

## Sample Inference Response

```json
[
  {
    "label": "POSITIVE",
    "score": 0.9998475313186646
  }
]
```

## Production Deployment Checklist

- [ ] Auto-scaling policy configured
- [ ] CloudWatch monitoring enabled
- [ ] Custom domain (optional)
- [ ] Model versioning implemented
- [ ] Security groups configured
- [ ] Endpoint lifecycle management

## Resource Management

**Critical:** Execute cleanup after testing:

```python
predictor.delete_endpoint(delete_endpoint_config=True)
```

This prevents unexpected charges from idle endpoints.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Role permissions | Attach `AmazonSageMakerFullAccess` policy |
| Deployment timeout | Use smaller instance type (`ml.t3.medium`) |
| Model not found | Verify `HF_MODEL_ID` exists |
| High latency | Switch to GPU instance |

## Next Steps

1. **Model Exploration:** Browse [Hugging Face Models](https://huggingface.co/models?pipeline_tag=text-classification&sort=trending)
2. **Streaming UI:** Integrate with Streamlit/Gradio
3. **Batch Processing:** Implement SageMaker Batch Transform
4. **Multi-Model:** Deploy ensemble endpoints
5. **Monitoring:** Add CloudWatch dashboards

## References

- [AWS SageMaker Hugging Face Documentation](https://docs.aws.amazon.com/sagemaker/latest/dg/hugging-face.html)
- [Twitter RoBERTa Sentiment Model](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest)
- [SageMaker Inference Pricing](https://aws.amazon.com/sagemaker/pricing/)
- [Hugging Face Inference Endpoints](https://huggingface.co/docs/sagemaker/inference)

---

*Built with AWS SageMaker + Hugging Face Transformers*