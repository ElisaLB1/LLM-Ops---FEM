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

## Session 1: Introduction to LLMOps

Albert School 2025-2026

Mathieu SOUL

---

# Lesson Plan

1. What is LLMOps?
2. Key LLMOps Components
3. Course Overview and Evaluation

---

# What is LLMOps?

1. DevOps
2. MLOps
3. What are LLMs?
4. Why LLMOps?

---

# The Problem

<div class="columns">
    <div>
        There are <b>two objectives</b> when developing software:
        <ul>
            <li>Develop new features</li>
            <li>Guarantee a stable and secure production</li>
        </ul>
        These objectives are often in conflict! 
        <br>
        <br>
        Also, making a successful product means <b>iterating quickly</b> on user feedback. This means <b>deploying and testing often</b>!
    </div>
    <div align="center">
        <img src="./media/dev_vs_ops.png" width=80%>
        <br>
        The good fight
        <br>
    </div>
</div>

---

# The Software Development Life Cycle

<div class="columns">
    <div>
        Adding a new feature to a software product is a complex process.
        <br>
        <br>
        Traditionally, the steps are split between <b>two teams</b> with different technical skills.
        <ul>
            <li><b>Dev team</b> - writes and tests the application code</li>
            <li><b>Ops team</b> - deploys the code to production, and ensures its stability.</li>
        </ul>
    </div>
    <div align="center">
        <br>
        <br>
        <img src="./media/devops_cycle.png" width=120%>
        <!-- Source: https://www.cyberfella.co.uk/2020/03/23/what-is-devops/ -->
        <br>
        The DevOps Cycle
        <br>
    </div>
</div>

---

# So what is DevOps?
We can define DevOps as:

> Devops is a set of practices and tools, as well as a cultural philosophy. 
Its goal is to automate and integrate the processes between development and IT (information technology) teams.
>
> \- Atlassian

In other words, DevOps is a way to <b>bridge the gap</b> between development and operations teams through <b>processes and tools</b>.

The **effort** in building DevOps practices and tools should be scaled in regards of the **delivery rhythm** and **production level** of the project!

---

# DevOps Examples
<div align="center">
    <img src="./media/devops_cycle_examples.jpg" width=70% >
    <br>
    Tools of the trade
    <!-- Source: https://www.cyberfella.co.uk/2020/03/23/what-is-devops/ -->
</div>

---

# But what about ML?

Creating and application with Machine Learning models **adds complexity** to the development life cycle.

What are the some of the main differences?
1. You need to **train** a model (and with **good data**)
2. You need to predict with the model on data that is **similar** to the training data
3. Deploying now means deploying both **application code** and **model**
4. Your application is **non-deterministic** - how can you test and monitor it?

---

# MLOps?


<div class="columns">
    <div>
        <img src="./media/mlops_cycle_1.jpg" width=100%>
    </div>
    <div align="center">
        <img src="./media/mlops_cycle_2.png" width=60%>
        <img src="./media/mlops_cycle_3.jpg" width=60%>
    </div>
</div>
<div align="center">
    There are <b>many models</b> of MLOps - this is a relatively new field!
</div>

---

# MLOps

What we can retain is that MLOps is the **extension of DevOps to Machine Learning**.

To paraphrase:
> MLOps is a set of practices and tools, as well as a cultural philosophy. 
Its goal is to automate and integrate the processes between development and IT (information technology) teams, including Data Scientists and Analysts!
>
> \- Atlassian (not really)

We'll be focusing on **a few main** MLOps practices and tools in this course!

---

# What are LLMs?


<div> 
    <b>Language Models (LMs)</b> are systems that learn to predict the next word given previous words. 
    <br>
    <br>
    Here's a brief history of <b>Natural Language Processing</b> (NLP):
    <ul>
        <li>1950s: rule-based and n-gram models </li>
        <li>2000s: statistical + neural LMs (word2vec, RNNs, LSTMs) </li>
        <li>2017:  <b>Transformers</b> revolution ("Attention is All You Need") </li>
        <li>2018–now: <b>Large Language Models (LLMs)</b> trained on massive text corpora with billions of parameters </li>
    </ul>
</div> 

---

# What are LLMs?

We'll go into more details in the fine-tuning session, but for now we can say that LLMs are **enormous neural networks** that:
- Accept **text** as input
- Generate **probabilities** on what the next word is, and chooses accordingly
- Output **text** (recursively)

<div align="center">
    <img src="./media/simple_llm.avif" width=80% ></i>
</div>

---

# Why LLMOps?

In the same way that **Machine Learning** adds complexity to **software development**, **LLMs** add specific complexity to **traditional ML**.

What are the some of the main differences?
1. LLMs are **huge** models (up to 1T parameters) - training and inference are costly and need **specific infrastructure**
2. Evaluating text generation is **hard** - how can you test and monitor it?
3. In many cases, a lot of the "fine-tuning" is done through **prompt engineering**, **workflow** or **agentic** developments
    - Deploying now means deploying a model, prompt/code around the model, and the application itself!

---

# Key Components

1. Orchestration
2. Experiment Tracking
3. Model Registry
4. Containerized Deployment
5. Model Monitoring

---

# Orchestration - the Problem

<div class="columns">
    <div>
        Iterating on a model means running <b>multiple times</b> a <b>series of steps</b>:
        <ol>
            <li>Data processing</li>
            <li>Training </li>
            <li>Evaluation</li>
        </ol>
        The objective of orchestration tools is to <b>automate</b> these steps, to reduce <b>friction</b> and <b>human error</b>.
    </div>
    <div>
        <h3>🚩 Common orchestration red flags</h3>
        <ul>
            <li>"I re-process my data the same way every time I run my training notebook..."</li>
            <li>"I put the path to the wrong dataset in my config file!"</li>
            <li>"I forgot to update my evaluation metrics after changing the model!"</li>
        </ul>
    </div>
</div>

---

# Orchestration - what is a good tool?

<div class="large-and-small-columns">
    <div>
        A good orchestration tool should:
        <ol>
            <li>Allow you to define a <b>Directed Acyclic Graph (DAG)</b></li>
            <li>Provide a <b>user-friendly interface</b> for monitoring and managing workflows</li>
            <li>Reduce the <b>number of manual tasks</b> to run a full pipeline (ideally down to one!)</li>
            <li><b>[LLMs]</b> Run on scalable cloud infrastructure.</li>
        </ol>
        In this course, we'll be using <b>Kubeflow Pipelines</b> as our orchestration tool.
    </div>
    <div align="center">
        <img src="./media/dvc_logo.jpeg" width=40%>
        <img src="./media/airflow_logo.png" width=40%>
        <br>
        <img src="./media/vertex_ai_logo.png" width=80% >
    </div>
</div>

--- 
# Experiment Tracking - the Problem

<div class="columns">
    <div>
        Even if you have a great orchestration tool, you'll need a way to <b>track</b> the different experiments you run, especially in a <b>team setting</b>!
        <br>
        <br>
        An experiment tracker is a tool that stores experiments in a structured way, remotely. This way, iterations are <b>reproducible</b>, <b>comparable</b>, and <b>shareable</b>.
    </div>
    <div>
        <h3>🚩 Common tracking red flags</h3>
        <ul>
            <li>"I forgot which learning rate I used for that model which has the best results..."</li>
            <li>"He's on vacation and has the model on his computer!"</li>
            <li>"Oh no I think I overwrote my model..."</li>
        </ul>
    </div>
</div>

---

# Experiment Tracking - what is a good tool?

<div class="large-and-small-columns">
    <div>
        A good experiment tracking tool should:
        <ol>
            <li>Allow you to log <b>parameters</b>, <b>metrics</b>, <b>datasets</b>, and <b>models</b>.</li>
            <b>[LLMs]</b> As well as prompts and LLM metric specifics!
            <li>Store everything in a <b>centralized</b> and <b>remote</b> location accessible to the entire team.</li>
            <li>Provide a <b>user-friendly interface</b> for viewing and comparing experiments.</li>
        </ol>
        In this course, we'll be using <b>Vertex AI Experiments</b> as our experiment tracking tool.
    </div>
    <div align="center">
        <img src="./media/mlflow_logo.png" width=70%>
        <br>
        <img src="./media/vertex_ai_logo.png" width=80% >
    </div>
</div>

---

# Model Registry - the Problem

<div class="columns">
    <div>
        Once you have a model that performs well, you'll need a way to <b>store</b> it and its relevant <b>metadata</b> (dataset it was trained on, metrics...), and eventually <b>deploy</b> it to production!
        <br>
        <br>
        A model registry is a tool that stores <b>models</b>, their <b>metadata</b>, and how they should be <b>deployed</b>.
    </div>
    <div>
        <h3>🚩 Common model registry red flags</h3>
        <ul>
            <li>"I don't know which model version is currently in production..."</li>
            <li>"I can't find the model that performed best on the validation set..."</li>
            <li>"I think I overwrote the production model..."</li>
        </ul>
    </div>
</div>

---

# Model Registry - what is a good tool?

<div class="large-and-small-columns">
    <div>
        A good model registry tool should:
        <ol>
            <li>Allow you to store <b>models</b>, their metadata, and how they should be deployed.</li>
            <b>[LLMs]</b> As well as prompts, workflows, or agent code!
            <li>Provide a <b>versioning</b> system.</li>
            <li>Provide a <b>user-friendly interface</b> for viewing and comparing models.</li>
        </ol>
        In this course, we'll be using <b>Vertex AI Model Registry</b> as our model registry tool.
    </div>
    <div align="center">
        <img src="./media/mlflow_logo.png" width=70%>
        <br>
        <img src="./media/vertex_ai_logo.png" width=80% >
    </div>
</div>


---

# Deployment - the Problem

<div class="columns">
    <div>
        Often, your development environment is <b>different</b> from your production environment.
        <br>
        It's important to identify <b>precisely</b> what is needed for your model to run correctly!
        <h3>🚩 Common deployment red flags</h3>
        <ul>
            <li>"It says <code>ModuleNotFoundError: numpy>2.2</code>"</li>
            <li>"But it works on my machine!"</li>
        </ul>
    </div>
    <div>
        Examples of items that need to match between environments:
        <ul>
            <li>Code and data (model weights)</li>
            <li>Python versioned dependencies</li>
            <li>Non-Python dependencies (curl...)</li>
            <li>Credentials, environment variables</li>
            <li>CPU architecture / GPU drivers</li>
            <li>Minimal disk space / RAM...</li>
        </ul>
    </div>
</div>

---

# Deployment - Git and Virtual Environments

<div class="columns">
    <div>
        <h3>Tracking code with Git</h3>
        The standard in the software industry is to use <b>Git</b> for version control of code files.
        <br>
        <br>
        <img src="./media/feature_git_flow.png">
        <br>
    </div>
    <div>
        <h3>Managing dependencies with Virtual Environments</h3>
        Virtual environments allow you to create <b>isolated Python environments</b> for each project with their <b>Python version</b> and <b>dependencies</b>.
        <br>
        <br>
        There are several package mangers and virtual environment tools, we'll use <code>uv</code>.
    </div>
</div>


---

# Deployment - Environment Variables

<div class="columns">
    <div>
        <h3>Environment Variables</h3>
        Environment variables are a way to <b>store configuration</b>, <b>credentials</b> or <b>secrets</b> outside of your code tracked by Git.
        <br>
        <br>
        It's common to use a <code>.env</code> file at the project root.
        <b>Do not track it with Git!</b>
        <br>
        <br>
        Instead, you can use a <code>.env.example</code> file with the names of the variables needed.
    </div>
    <div>
        <br>
        <br>
        Many tools expect environment variables to be set, like Python itself of the Google Cloud SDK.
        <br>
        <br>
        <img src="./media/env_example_file.png" width=200%>
    </div>
</div>

---


# Deployment - Containerization with Docker
<div class="large-and-small-columns">
    <div>
        <h3>Containerization with Docker</h3>
        The industry standard to ensure that your code runs the same way in any environment is to use <b>containerization</b> tools, the most popular being <b>Docker</b>.
        <br>
        <br>
        A container is a <b>standalone executable package of software</b>:
        <ul>
            <li><b>standalone</b> – includes everything it needs to run </li>
            <li><b>executable</b> – can be run like a program</li>
        </ul>
    </div>
    <div align="center">
        <img src="./media/docker_logo.png" width=100%>
        <br>
    </div>
</div>

---

# Model Monitoring - the Problem

Unlike traditional software that can be extensively tested, ML models can have great training metrics but **perform poorly in production**!

Sometimes, monitoring performance in production is easy (forecasting...), but often you need to find **proxy metrics** to get feedback (like button, click-through...).

Examples of issues that can arise in production:
1. <b>Data Drift</b> - the data in production becomes different from the training data
2. <b>Performance Drift</b> - the underlying patterns in the data have changed
3. <b>Concept Drift</b> - the intention of users using the model have changed

---

# Model Monitoring - what is a good tool?

<div class="large-and-small-columns">
    <div>
        A good model monitoring tool should:
        <ol>
            <li>
                Keep detailed and easy to read <b>logs</b> of model <b>inputs</b> and <b>outputs</b>.
                <br>
                <b>[LLMs]</b> This means the <b>entire conversation history</b>!
            </li>
            <li>Compute and track <b>metrics</b> over time.</li>
            <li>Provide a <b>user-friendly interface</b> for monitoring models in production.</li>
        </ol>
        In this course, we'll be using <b>Langfuse</b> as our model monitoring tool.
    </div>
    <div align="center">
        <br>
        <img src="./media/langfuse_logo.png" width=70%>
    </div>

---

# Some other important components

There are other important components of LLMOps that we won't cover in depth in this course, but that you should be aware of:
- CI/CD - How can I automate testing and deployment?
- IAM roles, permissions - How can I manage access to my data, models, application interface?
- Infrastructure monitoring - How can I ensure my model's response time?
- Testing (unit, integration)

---

# Using the Cloud



Especially with LLMs, we need significant compute resources for training and inference.

Cloud providers offer:
- **Scalable infrastructure** - you pay for what you use, and the amount of resources mobilized can be adjusted dynamically
- **Access to GPUs** - necessary for LLMs!
- **Managed services** - for an extra cost, no need to take care of certain difficult tasks like setting up Kubernetes clusters, or creating API endpoints...

We'll be using **Google Cloud Platform (GCP)** in this course.

---

# Course Overview and Evaluation

---

# What we're going to build

<div align="center">
    <img src="./media/course_architecture_schema.png" width=120%>
</div>

---

# Step by Step

Here's the plan per session:
1. Introduction and project setup
2. Data transformation (first Kubeflow pipeline)
3. Model fine-tuning and evaluation steps
4. Experiment tracking, model registry, and deployment
5. User interface and monitoring
6. Final project presentations / Feedback

---

# How a session works

We'll be building the architecture step by step, teaching an open source Microsoft **Phi-3-mini-4k-instruct** SLM to speak like Yoda!

Each session will be split into two parts:
1. **Thoery** - what just happened!
2. **Practice** - follow the practice guide to implement the relevant parts of the architecture

At the end of each session, I'll post a **solution** that you can re-use for the next session (and final project).

⚠️ Using Cloud services **incurs costs**! Normally we should stay well under 50$, but remember to **check pricing and billing pages** and **delete resources** you don't use!

---

# Evaluation

The grade is split into 70% project, 30% attendance and participation.

Details about the project:
- Groups of 2-3 people
- Build an end-to-end LLMOps flow (same steps as in the course), but adapted to a <b>text generation</b> use case of your design!
    - An example - fine tune the model as a coding assistant by using a dataset of coding questions and answers
- Present your project in the last session
    - Live demo (if possible)
    - Explanation of problems encountered and changes made

---

# Any questions?

---

# Onto the practice!
