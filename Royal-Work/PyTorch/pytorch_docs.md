# 📘 PyTorch Personal Documentation (Basics)

---

# 🧠 Level 1 — Concepts (Understand PyTorch)

## 1. What is PyTorch

PyTorch is an **open-source deep learning framework** used for building machine learning and neural network models.

It is widely used in:

* Computer Vision
* Natural Language Processing
* Deep Learning research

Developed by **Meta AI**.

### Key Features

* Dynamic computation graph
* GPU acceleration
* Python-friendly
* Strong deep learning ecosystem

---

# 2. PyTorch Workflow

Typical deep learning workflow:

```
Data → Tensor → Model → Loss Function → Optimizer → Training → Evaluation
```

Steps:

1. Load dataset
2. Convert data into tensors
3. Build model
4. Calculate loss
5. Update weights using optimizer
6. Evaluate model

---

# 3. Tensors

Tensor is the **main data structure in PyTorch**.

It is similar to **NumPy arrays**, but supports:

* GPU computation
* Automatic differentiation

### Tensor Dimensions

| Type   | Example                 |
| ------ | ----------------------- |
| Scalar | 5                       |
| Vector | [1,2,3]                 |
| Matrix | [[1,2],[3,4]]           |
| Tensor | multi-dimensional array |

---

# 4. Tensor Creation

PyTorch provides many ways to create tensors.

Common methods:

* `torch.tensor()`
* `torch.zeros()`
* `torch.ones()`
* `torch.rand()`
* `torch.arange()`

---

# 5. Tensor Attributes

Every tensor has properties:

| Attribute | Meaning    |
| --------- | ---------- |
| shape     | dimensions |
| dtype     | data type  |
| device    | CPU or GPU |

Example shape:

```
(3,) → vector
(2,3) → matrix
```

---

# 6. Tensor Operations

PyTorch supports mathematical operations similar to NumPy.

Common operations:

* Addition
* Subtraction
* Multiplication
* Division
* Matrix multiplication

---

# 7. Tensor Reshaping

Sometimes we need to change tensor dimensions.

Common methods:

* `reshape()`
* `view()`
* `squeeze()`
* `unsqueeze()`

Used when preparing data for neural networks.

---

# 8. Autograd (Automatic Differentiation)

Autograd automatically computes **gradients**.

Gradients are required for **backpropagation** in neural networks.

Key concepts:

| Term          | Meaning           |
| ------------- | ----------------- |
| requires_grad | track gradients   |
| backward()    | compute gradients |
| grad          | stores gradient   |

---

# 9. Neural Networks in PyTorch

PyTorch provides **torch.nn module** to build neural networks.

It includes:

* Layers
* Activation functions
* Loss functions

Example layers:

| Layer   | Purpose               |
| ------- | --------------------- |
| Linear  | Fully connected layer |
| Conv2d  | Convolution layer     |
| ReLU    | Activation function   |
| Dropout | Prevent overfitting   |

---

# 10. Activation Functions

Activation functions introduce **non-linearity** in neural networks.

Common activation functions:

* ReLU
* Sigmoid
* Tanh
* Softmax

Without activation functions, neural networks behave like linear models.

---

# 11. Loss Functions

Loss functions measure **model prediction error**.

Lower loss means better performance.

Common loss functions:

| Loss             | Used for              |
| ---------------- | --------------------- |
| MSELoss          | Regression            |
| CrossEntropyLoss | Classification        |
| BCELoss          | Binary classification |

---

# 12. Optimizers

Optimizers update model weights to reduce loss.

Common optimizers:

* SGD
* Adam
* RMSprop

Adam is the **most commonly used optimizer**.

---

# 13. Training Loop

Training loop is the process where the model learns from data.

Steps:

1. Forward pass
2. Compute loss
3. Backpropagation
4. Update weights

This process repeats for multiple **epochs**.

---

# 14. Model Modes

PyTorch models have two modes:

### Training Mode

```
model.train()
```

Used during training.

### Evaluation Mode

```
model.eval()
```

Used during testing or inference.

---

# 15. Disabling Gradients

During inference we disable gradients to save memory.

```
torch.no_grad()
```

Benefits:

* Faster computation
* Lower memory usage

---

# 16. Dataset and DataLoader

PyTorch provides utilities to load data efficiently.

Modules:

```
torch.utils.data.Dataset
torch.utils.data.DataLoader
```

Features:

* batching
* shuffling
* parallel loading

---

# 17. GPU Usage

PyTorch supports GPU acceleration.

Device selection:

```
cuda → GPU
cpu → CPU
```

GPU training is significantly faster for large models.

---

# 18. Saving and Loading Models

After training, models can be saved for later use.

Two methods:

* Save model parameters
* Load trained model

---

---

# 💻 Level 2 — Code Examples

## Tensor Creation

```python
import torch

a = torch.tensor([1,2,3])
b = torch.zeros(3)
c = torch.ones(3)
d = torch.rand(3)

print(a,b,c,d)
```

---

## Tensor Operations

```python
x = torch.tensor([1,2])
y = torch.tensor([3,4])

print(x + y)
print(x * y)
```

---

## Autograd Example

```python
import torch

x = torch.tensor(2.0, requires_grad=True)

y = x**2 + 3*x + 1

y.backward()

print(x.grad)
```

---

## Simple Neural Network Layer

```python
import torch.nn as nn

model = nn.Linear(10,1)

print(model)
```

---

## Loss Function

```python
import torch.nn as nn

criterion = nn.CrossEntropyLoss()
```

---

## Optimizer

```python
import torch.optim as optim

optimizer = optim.Adam(model.parameters(), lr=0.001)
```

---

## Training Loop

```python
for epoch in range(epochs):

    optimizer.zero_grad()

    output = model(X)

    loss = criterion(output, y)

    loss.backward()

    optimizer.step()
```

---

## Evaluation Mode

```python
model.eval()

with torch.no_grad():
    predictions = model(X_test)
```

---

## Save Model

```python
torch.save(model.state_dict(),"model.pth")
```

---

## Load Model

```python
model.load_state_dict(torch.load("model.pth"))
```

---

# ⚡ Level 3 — Quick Revision (PyTorch Cheatsheet)

### PyTorch Workflow

```
Data → Tensor → Model → Loss → Optimizer → Training → Evaluation
```

---

### Core Modules

```
torch → tensor operations
torch.nn → neural network layers
torch.optim → optimizers
torch.utils.data → dataset and dataloader
```

---

### Training Steps

```
1 Forward pass
2 Compute loss
3 loss.backward()
4 optimizer.step()
5 optimizer.zero_grad()
```

---

### Most Used Functions

```
torch.tensor()
torch.zeros()
torch.ones()
torch.rand()

nn.Linear()
nn.ReLU()

optim.Adam()

model.train()
model.eval()

torch.save()
torch.load()
```

---

<!-- More about pytorch :  -->

# 7 Important PyTorch Topics (Real Users Know)

### 1️⃣ Custom Neural Networks with `nn.Module`

Real PyTorch users know how to **create their own neural network classes** instead of only using `nn.Linear`.

Key ideas:

* Inherit from `nn.Module`
* Define layers in `__init__`
* Define forward pass in `forward()`

Why important:
Most real models are **custom architectures**, not just single layers.

---

### 2️⃣ Dataset and DataLoader

Used to **efficiently load and preprocess data**.

Important components:

* `Dataset` → defines how data is loaded
* `DataLoader` → batching, shuffling, parallel loading

Why important:
Training models on large datasets requires **efficient data pipelines**.

---

### 3️⃣ Custom Dataset Class

Instead of loading simple arrays, PyTorch users create **custom datasets**.

Key methods:

* `__init__`
* `__len__`
* `__getitem__`

Why important:
Real-world datasets (images, text, CSV, etc.) require custom loading logic.

---

### 4️⃣ GPU Training (Device Management)

Real PyTorch users know how to run models on **GPU**.

Key ideas:

* `torch.device`
* `.to(device)`
* GPU vs CPU training

Why important:
Deep learning training is **extremely slow without GPU**.

---

### 5️⃣ Model Training Best Practices

Experienced users follow proper training structure.

Important practices:

* `model.train()` during training
* `model.eval()` during evaluation
* `torch.no_grad()` during inference
* gradient reset with `optimizer.zero_grad()`

Why important:
Incorrect training setup can produce **wrong results or memory issues**.

---

### 6️⃣ Saving and Loading Models Properly

Real PyTorch users know different saving approaches.

Two common methods:

* Save weights (`state_dict`)
* Save full model

Why important:
Models must be **saved for deployment and reuse**.

---

### 7️⃣ Transfer Learning

Using **pretrained models** and fine-tuning them.

Common pretrained models:

* ResNet
* VGG
* EfficientNet

Often loaded from **TorchVision**.

Why important:
Transfer learning is widely used in **industry projects**.

---

✅ If someone understands these **7 topics + PyTorch basics**, they can confidently say:

> **“I know PyTorch and can build deep learning models.”**

<!-- Some more Concepts  -->

## 1️⃣ Tensor Fundamentals

Tensors are the **core data structure in PyTorch**.
All data (images, text, numbers) must be converted into tensors before training a model.

Important things to know:

* Tensor creation
* Tensor shape
* Tensor operations
* CPU vs GPU tensors

Example functions:

* `torch.tensor()`
* `torch.zeros()`
* `torch.rand()`

---

## 2️⃣ Autograd (Automatic Differentiation)

PyTorch automatically computes gradients using **Autograd**.

Key ideas:

* `requires_grad=True`
* `backward()`
* `grad`

Why important:
Gradients are required for **backpropagation** during neural network training.

---

## 3️⃣ Neural Network Building with `torch.nn`

PyTorch provides the **`torch.nn` module** to create neural networks.

Common layers:

* `nn.Linear`
* `nn.Conv2d`
* `nn.ReLU`
* `nn.Dropout`

Most models are built by **combining multiple layers**.

---

## 4️⃣ Custom Models with `nn.Module`

Real PyTorch models are built by creating **custom classes**.

Steps:

1. Inherit from `nn.Module`
2. Define layers in `__init__`
3. Define forward pass in `forward()`

Why important:
Most real-world architectures require **custom model definitions**.

---

## 5️⃣ Loss Functions

Loss functions measure **how wrong the model prediction is**.

Examples:

| Task                       | Loss Function      |
| -------------------------- | ------------------ |
| Regression                 | `MSELoss`          |
| Binary classification      | `BCELoss`          |
| Multi-class classification | `CrossEntropyLoss` |

Loss drives the **learning process**.

---

## 6️⃣ Optimizers

Optimizers update model weights to reduce loss.

Common optimizers:

* SGD
* Adam
* RMSprop

Example:

```python
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
```

---

## 7️⃣ Training Loop

The training loop is where the model learns.

Basic steps:

1 Forward pass
2 Compute loss
3 Backpropagation
4 Update weights

This loop repeats for multiple **epochs**.

---

## 8️⃣ Dataset and DataLoader

PyTorch provides tools for efficient data loading.

Key modules:

* `Dataset`
* `DataLoader`

Features:

* batching
* shuffling
* parallel loading

Why important:
Real-world datasets are usually **large and complex**.

---

## 9️⃣ GPU Training

Deep learning models are usually trained on **GPUs**.

Important concept:

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
```

Then move data and model:

```python
model.to(device)
data.to(device)
```

GPU training is **much faster for large models**.

---

## 🔟 Model Saving and Loading

After training, models must be saved for reuse.

Most common method:

```python
torch.save(model.state_dict(),"model.pth")
```

Load model:

```python
model.load_state_dict(torch.load("model.pth"))
```

Models can later be used for **inference or deployment**.

---

# ⚡ Quick Summary

If you understand these **10 concepts**, you know **real PyTorch basics**:

```
1 Tensor fundamentals
2 Autograd
3 torch.nn layers
4 Custom models (nn.Module)
5 Loss functions
6 Optimizers
7 Training loop
8 Dataset & DataLoader
9 GPU training
10 Model saving & loading
```

---


<!-- 5 common mistakes beginners make in PyTorch -->

---

## 1️⃣ Forgetting `optimizer.zero_grad()`

### Problem

Gradients **accumulate by default** in PyTorch.
If you don’t reset them every iteration, gradients become incorrect.

### Wrong Idea

People think gradients reset automatically like in some frameworks.

### Correct Pattern

```python
for epoch in range(epochs):

    optimizer.zero_grad()   # reset gradients

    output = model(X)

    loss = criterion(output, y)

    loss.backward()

    optimizer.step()
```

### Key Point

Always reset gradients before backpropagation.

---

## 2️⃣ Not Switching Between `train()` and `eval()`

### Problem

Some layers behave differently during training and testing.

Examples:

* Dropout
* BatchNorm

### Training Mode

```python
model.train()
```

### Evaluation Mode

```python
model.eval()
```

### Key Point

Always switch modes properly.

---

## 3️⃣ Forgetting `torch.no_grad()` During Inference

### Problem

Gradients are calculated even when they are not needed.

This causes:

* extra memory usage
* slower predictions

### Correct Way

```python
model.eval()

with torch.no_grad():
    predictions = model(X_test)
```

### Key Point

Use `torch.no_grad()` for inference.

---

## 4️⃣ Device Mismatch (CPU vs GPU)

### Problem

Model is on GPU but data is on CPU (or vice versa).

This produces errors like:

```
Expected all tensors to be on the same device
```

### Correct Way

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model.to(device)
data = data.to(device)
```

### Key Point

Model and data must be on the **same device**.

---

## 5️⃣ Using Wrong Loss Function for Task

### Problem

Using incorrect loss functions causes poor model performance.

Examples:

| Task                       | Correct Loss       |
| -------------------------- | ------------------ |
| Regression                 | `MSELoss`          |
| Binary classification      | `BCELoss`          |
| Multi-class classification | `CrossEntropyLoss` |

### Key Point

Choose the **loss function according to the problem type**.

---

# ⚡ Quick Summary

```
1 Reset gradients → optimizer.zero_grad()
2 Switch modes → model.train() / model.eval()
3 Disable gradients → torch.no_grad()
4 Device consistency → model & data on same device
5 Correct loss function for task
```

---


