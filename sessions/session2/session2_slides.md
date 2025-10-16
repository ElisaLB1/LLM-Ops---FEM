---
marp: true
paginate: true
style: |
  .columns {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1rem;
  }
  .small-and-large-columns {
    display: grid;
    grid-template-columns: 1fr 2fr;
    gap: 1rem;
  }
  .large-and-small-columns {
    display: grid;
    grid-template-columns: 2fr 1fr;
    gap: 1rem;
  }
---

# LLMOps

## Session 2: Kubeflow Pipelines and Data Transformation

Albert School 2025-2026

Mathieu SOUL

---

# Lesson Plan

1. Kubeflow Pipelines Overview
2. Data transformation for LLMs

---

# Kubeflow Pipelines Overview

1. What is Kubeflow Pipelines?
2. Key Concepts
3. Vertex AI Integration

---

# What is Kubeflow Pipelines?

Before **Kubeflow**, there was **Kubernetes** (2014)...

> Kubernetes is a portable, extensible, open source platform for managing containerized workloads and services
> \- Kubernetes documentation

In a context where **Moore's Law** was in full effect, many organizations were having difficulties **scaling** their growing workloads.

Kubernetes leveraged an emerging containerization technology (**Docker**) to create a system to **manage** and **orchestrate** **containers** with strong **abstraction** of the underlying **infrastructure**.

---

# What is Kubeflow Pipelines?

Kubeflow was created in 2017 to bring **machine learning** workloads to **Kubernetes**.

> Kubeflow is the foundation of tools for AI Platforms on Kubernetes.
> \- Kubeflow documentation

Kubeflow contains several projects to cover the entire ML lifecycle:
- **Pipelines** for orchestration
- **Katib** for hyperparameter tuning
- **KServe** for model serving...

Kubernetes and Kubeflow are used **under the hood** by many cloud providers for their managed services (for example **Vertex AI**)!

---

# Kubeflow Pipelines Key Concepts - Component


A pipeline component is the **fundamental building block** for a pipeline - it packages **code** and its **dependencies** so that it can be run **anywhere**, and be **reused** in multiple pipelines.

A component consists of:
- **Code** - Typically a Python function.
- **Dependencies** - Libraries and packages, environment variables, etc.
- **Base Image** - A Docker image to be used to create the container for the component's execution.
- **Interface** - Inputs and outputs of the component.

---

# Kubeflow Pipelines Key Concepts - Component

Here's an example from the documentation:
```python
from kfp.dsl import component, Output, Dataset


@component(
    base_image="python:3.12-slim-bookworm",
    packages_to_install=["pandas>=2.2.3"],
)
def process_data(output_data: Output[Dataset]):
    import pandas as pd

    data = pd.DataFrame(data=[[1,2,3],[4,5,6]], columns=["a","b","c"])
    data.to_csv(output_data.path)

```

---

# Kubeflow Pipelines Key Concepts - Artifact

<div class="columns">
    <div>
    Artifacts are tracked pieces of <b>data</b> that are produced or consumed by pipeline steps.
    <br>
    This helps visualize the <b>flow of data</b>, and store <b>metadata</b>.
    <br>
    An artifact has three main properties:
    <ul>
        <li><b>.path</b> - location of the artifact, Vertex KFP backend maps it to a GCS location</li>
        <li><b>.name</b> - can't be overwritten on Vertex</li>
        <li><b>.metadata</b> - additional information about the artifact in key-value pairs</li>
    </ul>
    </div>
    <div align="center">
        <img src="./media/pipeline_with_artifacts.png" height=80%>
    </div>
</div>

---

# Kubeflow Pipelines Key Concepts - Artifact

In addition to the generic `Artifact`, there are three more specific artifact types: **Dataset**, **Model**, and **Metrics**.

Artifacts can be used as **inputs** or **outputs** of a component using `Input[ArtifactType]` and `Output[ArtifactType]` syntax on the componoent function signature.

When using KFP with the Vertex AI backend, all artifacts are stored in a **GCS bucket** under the hood.

When writing a simple file as a Dataset, you can use the `OutputPath("Dataset")` as a shortcut instead of explicitly creating an `Output[Dataset]` artifact.

---

# Keubflow Pipelines Key Concepts - Artifact

Here's an example of a metrics Artifact being used as an output of a component:

```python
from kfp.dsl import component, Output, Metrics

def fine_tuning_component(
    dataset: Input[Dataset], metrics: Output[Metrics], model: Output[Model]
):
    parameters = {
        "model_name": "microsoft/Phi-3-mini-4k-instruct",
        "learning_rate": 3e-4,
        "num_epochs": 10,
    }
    # Training code...
    metrics.log_metric("final_loss", final_loss)
    for metric_name, metric_value in parameters.items():
        metrics.log_metric(metric_name, metric_value)

```

---

# Kubeflow Pipelines Key Concepts - Pipeline

A pipeline is a collection of **components** that are connected together. 

It consists of:
- **Input parameters** - pipeline-level metadata parameters like it's name, the pipeline root...
- **Components** - The building blocks of the pipeline.
- **Control logic** - The flow of the components, including conditionals and loops, artifacts passing...
- **Runtime logic** - How the pipeline is executed, including scheduling, retries...


---

# Kubeflow Pipelines Key Concepts - Pipeline

Here's an example of a simple pipeline definition from the documentation:

```python
from kfp.dsl import component, pipeline

@component()
def add(a: float, b: float) -> float:
    return a + b    

@component()
def multiply(a: float, b: float) -> float:
    return a * b

@pipeline(name="arithmetic-pipeline")
def arithmetic_pipeline(a: float, b: float):
    step1 = add(a, b)
    step2 = multiply(step1.output, 2.0)
```

---

# Kubeflow Pipelines Key Concepts - Job

Once a pipeline is defined, it must be **compiled** and **submitted** as a **job** to be executed on Vertex AI. You can **pass arguments** to the pipeline at job submission time!

```python
from google.cloud import aiplatform
from kfp import compiler

aiplatform.init(project=PROJECT_ID, location=REGION)
compiler.Compiler().compile(
    pipeline_func="model_training_pipeline", package_path="pipeline.json"
)
job = aiplatform.PipelineJob(
    display_name="model_training_pipeline",
    template_path="pipeline.json",
    parameter_values={"raw_dataset_uri": RAW_DATASET_URI},
)
job.submit()
```

--- 

# Vertex AI Integration

Once a job is submitted, you can see it in the **Vertex AI console**, and monitor its progress.
All artifacts will be stored in the **GCS bucket** you specified as the **pipeline root**.

<div align="center">
    <img src="./media/vertex_pipelines_ui.png" width=80%>
</div>

---

# Data Transformation for LLMs

1. How are LLMs trained and fine-tuned?
3. Data processing for fine-tuning LLMs

---

# Base LLMs

A Machine Learning problem is **supervised** if **labeled data** is available for training, **unsupervised** otherwise.

As we saw in the previous session, LLMs are first trained on a **large corpus of text data** to predict the next token.

<div align="center">
    <img src="./media/simple_llm.avif" width=70%>
</div>

This is a **self-supervised** task, as the data is not labeled by humans, but the label is available to the model to calculate loss.

---

# The InstructGPT / ChatGPT revolution

Base LLM Models aren't particularly **good chat bots**, or at following **instructions** since they were trained to predict **the next token** based on their dataset.
```
# An example of a plausible but useless next token prediction!
The capital of Australia is...
> often a question that people get wrong.
```
The idea behind InstructGPT and ChatGPT in 2022 was to **fine-tune** these base LLMs on examples of **instructions** being followed and useful **conversations**.

This led to the birth of the **Instruct** and **Chat** LLMs (the practice will used an `Phi-3-mini-4k-instruct` model)!

---

# The Instruct / Chat LLM training process

Two main techniques for fine-tuning Base LLMs: **Supervised Fine-Tuning** (SFT) and **Reinforcement Learning with Human Feedback** (RLHF).
<div align="center">
    <img src="./media/llm_fine_tuning_flow.jpg" width=70%>
    <!-- Source: https://cameronrwolfe.substack.com/p/understanding-and-using-supervised -->
</div>

---

# Supervised Fine-Tuning (SFT)

<div class="small-and-large-columns">
    <div>
    SFT consists in <b>fine-tuning</b> a Base LLM on a dataset of expected <b>input-output pairs</b>.
    <br>
    <br>
    SFT uses a <b>similar</b> training process as training the Base LLM, but only on the <b>output tokens</b>, and on dataset that mimics instructions or conversations.
    </div>
    <div align="center">
        <img src="./media/llama_sft_data_sample.jpg" width=140%>
        Data sample from the LLaMA SFT dataset
    </div>
</div>

---


# Reinforcement Learning with Human Feedback 

<div class="small-and-large-columns">
    <div>
    RLHF seeks to further fine-tune without the hassle of creating a large labeled dataset.
    <br>
    <br>
    It consists in using humans to <b>rank</b> outputs from the LLM, and training a <b>reward model</b> to mimic these rankings.
    </div>
    <div align="center">
        <img src="./media/rlhf_zoom.png" width=85%>
    </div>
</div>

---

# Additional fine-tuning

We'll go into more details next session, but the main way fine-tuning is done by organizations is through **additional SFT** on **custom datasets**.

Since the pre-trained model has already been trained on a **large corpus of text**, and **fine-tuned on instructions** (since we're using an instruct model), our dataset will need to:
- Use the same **tokenization** standard as the base model
- Use the same **instruction / conversation format** as the SFT dataset used for the model's initial fine-tuning

---

# Data Cleaning

Depending on the source of your data, you might need to do some **cleaning** before using it for fine-tuning.

A couple examples:
- Removing **HTML tags** if your data comes from web scraping
- Removing **languages**, **special characters** or **emojis** if your data comes from social media
- Removing **personal data** using entity recognition
- Normalization (lowercase, removing accents...)

A soup is only as good as it's ingredients - **look at your data**!

---

# Tokenization

LLMs don't process strings of text directly, they can only process **numbers** - converting text to numbers is done through **tokenization**. 

This means that text is:
- Split into smaller chunks called **tokens** (can be words, sub-words, or characters)
- Converted to **integers** using a **vocabulary** that maps tokens to integers
    - There are often **special tokens** to indicate the **start** or **end** of a sequence, or a word out of vocabulary.

Not all LLMs use the same tokenization method, so it's important to use the **same tokenizer** as the base model you're fine-tuning.

--- 

# Chat / Instruction templates

In particular, Instruct or Chat LLMs have been **fine-tuned** on instructions or conversations that follow a **certain format** - it's important to replicate it for further fine-tuning.

Here's the template for Phi-3 for example:

```bash
<|user|>

The birch canoe slid on the smooth planks.<|end|>

<|assistant|>

On the smooth planks, the birch canoe slid. Yes, hrrrm.<|end|>

<|endoftext|>
```

---

# Data processing steps philosophy

A couple items to keep in mind when deciding how to **split your data processing into different steps**:
- It's a good practice to separate data processing that's **model-agnostic** (cleaning) from **model-specific** processing (tokenization, formatting...)
    - If you change your model, you only have one step to change!
- If something takes a **long time** to run, or is likely to fail, it's a good idea to put it in its own step.
    - This way, if it fails, you don't have to re-run the whole pipeline!
    - You can also take advantage of **caching** to avoid re-running long steps.


---

# Any questions?

---

# Onto the practice!

<div align="center">
    <img src="./media/course_architecture_schema.png" width=120%>
</div>

