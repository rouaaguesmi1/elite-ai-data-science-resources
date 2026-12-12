# AI and Data Science Resources

A study guide to artificial intelligence and data science, organized from foundations to current research. Each area opens with a short explanation and a diagram of how its ideas connect, followed by the books and courses that teach it. Research papers are listed separately in chronological order, so the development of the field can be read as a sequence.

Most of the material is free online. Where a book is paid, the table says so.

## Contents

- [How the field fits together](#how-the-field-fits-together)
- [1. Programming and tools](#1-programming-and-tools)
- [2. Mathematics](#2-mathematics)
- [3. Probability and statistics](#3-probability-and-statistics)
- [4. Data science practice](#4-data-science-practice)
- [5. Classical machine learning](#5-classical-machine-learning)
- [6. Deep learning](#6-deep-learning)
- [7. Language models and NLP](#7-language-models-and-nlp)
- [8. Computer vision](#8-computer-vision)
- [9. Generative models](#9-generative-models)
- [10. Reinforcement learning](#10-reinforcement-learning)
- [11. Graph learning](#11-graph-learning)
- [12. LLM applications: retrieval and agents](#12-llm-applications-retrieval-and-agents)
- [13. MLOps and ML systems](#13-mlops-and-ml-systems)
- [Research papers in chronological order](#research-papers-in-chronological-order)
- [Papers by topic](#papers-by-topic)
- [YouTube channels](#youtube-channels)
- [Websites, blogs and newsletters](#websites-blogs-and-newsletters)
- [Practice](#practice)

## How the field fits together

```mermaid
flowchart TB
  MATH["Mathematics"] --> ML["Machine learning"]
  STATS["Probability and statistics"] --> ML
  STATS --- DS["Data science"]
  AI["Artificial intelligence"] --> ML
  AI --> SYM["Search, logic and planning"]
  ML --> CML["Classical ML<br/>linear models, trees, clustering"]
  ML --> DL["Deep learning"]
  ML --> RL["Reinforcement learning"]
  DS --- CML
  DS --- ENG["Data engineering and MLOps"]
  DL --> NLP["Language models"]
  DL --> CV["Computer vision"]
  DL --> GEN["Generative models"]
  DL --> GNN["Graph learning"]
  RL --> NLP
  NLP --> APPS["LLM applications<br/>retrieval and agents"]
```

The sections below follow this order of study. Later areas build on earlier ones, and the specializations after deep learning can be taken in any order.

```mermaid
flowchart TB
  A["Programming and tools"] --> B["Mathematics"] --> C["Probability and statistics"] --> D["Data science practice"] --> E["Classical ML"] --> F["Deep learning"]
  F --> G1["Language models"]
  F --> G2["Computer vision"]
  F --> G3["Generative models"]
  F --> G4["Reinforcement learning"]
  F --> G5["Graph learning"]
  G1 --> H["LLM applications"]
  E --> I["MLOps and systems"]
  H --> I
```

Levels used in the tables: **Introductory** assumes programming and school mathematics; **Intermediate** assumes the earlier sections; **Advanced** is graduate level; **Reference** is for looking things up.

## 1. Programming and tools

Everything else in this list assumes you can write Python, use Git and the command line, and query data with SQL. NumPy, pandas and a plotting library are the daily working set.

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/pdsh.svg" width="72" alt="Python Data Science Handbook"> | [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)<br><sub>Jake VanderPlas</sub> | Introductory | Free online | NumPy, pandas, Matplotlib and scikit-learn, with every chapter as a runnable notebook. |
| <img src="assets/covers/pda.svg" width="72" alt="Python for Data Analysis, 3rd ed."> | [Python for Data Analysis, 3rd ed.](https://wesmckinney.com/book/)<br><sub>Wes McKinney</sub> | Introductory | Free online | pandas in depth, written by the library's original author. |
| <img src="assets/covers/thinkpy.svg" width="72" alt="Think Python and Think Stats"> | [Think Python and Think Stats](https://greenteapress.com/wp/)<br><sub>Allen Downey</sub> | Introductory | Free online | Short, code-first introductions to programming and to statistics. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/missing.svg" width="150" alt="The Missing Semester of Your CS Education"> | [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/)<br><sub>MIT</sub> | Shell, Git, editors, debugging and other everyday tooling. |
| <img src="assets/covers/cs50ai.svg" width="150" alt="CS50&#x27;s Introduction to AI with Python"> | [CS50's Introduction to AI with Python](https://cs50.harvard.edu/ai/)<br><sub>Harvard</sub> | Search, knowledge, uncertainty and learning, with Python projects. |

## 2. Mathematics

Three areas of mathematics carry most of machine learning. Linear algebra describes data and model parameters, calculus gives the gradients that training follows, and probability turns predictions into losses that can be minimized.

```mermaid
flowchart LR
  LA["Linear algebra<br/>vectors, matrices, SVD"] --> EMB["Embeddings and attention<br/>dot products"]
  LA --> PCA["Dimensionality reduction<br/>PCA"]
  CALC["Multivariable calculus<br/>gradients, chain rule"] --> BP["Backpropagation"]
  PROB["Probability"] --> LOSS["Loss functions<br/>likelihood, cross-entropy"]
  INFO["Information theory<br/>entropy, KL divergence"] --> LOSS
  OPT["Optimization<br/>convexity, gradient descent"] --> TRAIN["Model training"]
  BP --> TRAIN
  LOSS --> TRAIN
```

Gradient descent follows the negative gradient downhill. On a stretched bowl, plain gradient descent zig-zags across the narrow direction; momentum averages past gradients and takes a smoother path.

<p align="center"><img src="assets/charts/gradient-descent.svg" alt="Gradient descent and momentum paths on a quadratic bowl" width="760"></p>

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/mml.svg" width="72" alt="Mathematics for Machine Learning"> | [Mathematics for Machine Learning](https://mml-book.github.io/)<br><sub>Deisenroth, Faisal, Ong</sub> | Introductory | Free online | Linear algebra, calculus, probability and optimization, limited to what ML uses. |
| <img src="assets/covers/strang.svg" width="72" alt="Introduction to Linear Algebra"> | [Introduction to Linear Algebra](https://math.mit.edu/~gs/linearalgebra/)<br><sub>Gilbert Strang</sub> | Introductory | Paid | Companion to MIT 18.06; builds geometric intuition for matrices. |
| <img src="assets/covers/axler.svg" width="72" alt="Linear Algebra Done Right, 4th ed."> | [Linear Algebra Done Right, 4th ed.](https://linear.axler.net/)<br><sub>Sheldon Axler</sub> | Intermediate | Free online | Proof-based treatment centred on linear maps rather than determinants. |
| <img src="assets/covers/boyd.svg" width="72" alt="Convex Optimization"> | [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/)<br><sub>Boyd, Vandenberghe</sub> | Advanced | Free online | Standard reference for convex sets, duality and optimization algorithms. |
| <img src="assets/covers/cookbook.svg" width="72" alt="The Matrix Cookbook"> | [The Matrix Cookbook](https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf)<br><sub>Petersen, Pedersen</sub> | Reference | Free online | Lookup table of matrix identities and derivatives. |
| <img src="assets/covers/mackay.svg" width="72" alt="Information Theory, Inference, and Learning Algorithms"> | [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/itila/book.html)<br><sub>David MacKay</sub> | Advanced | Free online | Connects entropy, coding and Bayesian inference to learning. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/mit1806.svg" width="150" alt="18.06 Linear Algebra"> | [18.06 Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)<br><sub>MIT OpenCourseWare</sub> | Gilbert Strang's lectures on the four fundamental subspaces. |
| <img src="assets/covers/mit18065.svg" width="150" alt="18.065 Matrix Methods in Data Analysis and ML"> | [18.065 Matrix Methods in Data Analysis and ML](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/)<br><sub>MIT OpenCourseWare</sub> | SVD, low-rank approximation and optimization for ML. |

## 3. Probability and statistics

Statistics is the discipline of reasoning from a sample to a population while being honest about uncertainty. Probability is its language.

```mermaid
flowchart LR
  P["Population<br/>unknown quantity"] -->|sampling| S["Sample data"]
  S --> E["Estimate<br/>mean, proportion, effect"]
  E --> U["Uncertainty<br/>standard error, interval, posterior"]
  U --> D["Decision<br/>test, forecast, action"]
  M["Model assumptions"] -.-> E
  M -.-> U
```

The central limit theorem explains why the normal distribution appears so often: averages of many independent draws become approximately normal even when the underlying data are skewed.

<p align="center"><img src="assets/charts/central-limit-theorem.svg" alt="Distribution of sample means approaching a normal curve" width="760"></p>

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/blitz.svg" width="72" alt="Introduction to Probability, 2nd ed."> | [Introduction to Probability, 2nd ed.](http://probabilitybook.net)<br><sub>Blitzstein, Hwang</sub> | Introductory | Free online | The textbook behind Harvard Stat 110, with many worked problems. |
| <img src="assets/covers/rethinking.svg" width="72" alt="Statistical Rethinking, 2nd ed."> | [Statistical Rethinking, 2nd ed.](https://xcelab.net/rm/)<br><sub>Richard McElreath</sub> | Intermediate | Paid | Bayesian modelling taught through causal reasoning; lectures are free. |
| <img src="assets/covers/psds.svg" width="72" alt="Practical Statistics for Data Scientists, 2nd ed."> | Practical Statistics for Data Scientists, 2nd ed.<br><sub>Bruce, Bruce, Gedeck</sub> | Introductory | Paid | Statistics concepts as they are used in day-to-day data work. |
| <img src="assets/covers/wasserman.svg" width="72" alt="All of Statistics"> | All of Statistics<br><sub>Larry Wasserman</sub> | Intermediate | Paid | A compact, rigorous survey of probability and inference. |
| <img src="assets/covers/bda.svg" width="72" alt="Bayesian Data Analysis, 3rd ed."> | [Bayesian Data Analysis, 3rd ed.](http://www.stat.columbia.edu/~gelman/book/)<br><sub>Gelman et al.</sub> | Advanced | Free online | Reference text for applied Bayesian modelling. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/stat110.svg" width="150" alt="Stat 110: Probability"> | [Stat 110: Probability](https://stat110.hsites.harvard.edu/)<br><sub>Harvard</sub> | Lectures, handouts and problems by Joe Blitzstein. |
| <img src="assets/covers/rethinkcourse.svg" width="150" alt="Statistical Rethinking lectures"> | [Statistical Rethinking lectures](https://github.com/rmcelreath/stat_rethinking_2024)<br><sub>Richard McElreath</sub> | Full Bayesian course with recorded lectures and homework. |

## 4. Data science practice

Data science is a loop rather than a pipeline: each step tends to send you back to an earlier one. Most of the time goes into getting, cleaning and understanding data.

```mermaid
flowchart TB
  Q["Question"] --> C["Collect and query<br/>SQL, APIs, files"]
  C --> W["Clean and tidy"]
  W --> X["Explore and visualize"]
  X --> M["Model<br/>statistics or ML"]
  M --> V["Validate<br/>holdout, experiment"]
  V --> R["Communicate<br/>report, dashboard"]
  R --> Q
  X -.-> W
  V -.-> M
```

Correlation in observational data is often driven by a third variable. Causal diagrams make that explicit, and randomized experiments (A/B tests) remove the arrow from the confounder to the treatment.

```mermaid
flowchart LR
  Z["Confounder<br/>e.g. how active a user is"] --> T["Treatment<br/>saw the new feature"]
  Z --> Y["Outcome<br/>purchases"]
  T -->|effect we want to measure| Y
```

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/r4ds.svg" width="72" alt="R for Data Science, 2nd ed."> | [R for Data Science, 2nd ed.](https://r4ds.hadley.nz/)<br><sub>Wickham, Cetinkaya-Rundel, Grolemund</sub> | Introductory | Free online | Import, tidy, transform, visualize, model; the workflow applies in any language. |
| <img src="assets/covers/wilke.svg" width="72" alt="Fundamentals of Data Visualization"> | [Fundamentals of Data Visualization](https://clauswilke.com/dataviz/)<br><sub>Claus Wilke</sub> | Introductory | Free online | How to choose and design charts that represent data accurately. |
| <img src="assets/covers/swd.svg" width="72" alt="Storytelling with Data"> | Storytelling with Data<br><sub>Cole Nussbaumer Knaflic</sub> | Introductory | Paid | Presenting analysis to non-technical audiences. |
| <img src="assets/covers/fpp3.svg" width="72" alt="Forecasting: Principles and Practice, 3rd ed."> | [Forecasting: Principles and Practice, 3rd ed.](https://otexts.com/fpp3/)<br><sub>Hyndman, Athanasopoulos</sub> | Intermediate | Free online | Time series decomposition, exponential smoothing, ARIMA and evaluation. |
| <img src="assets/covers/fes.svg" width="72" alt="Feature Engineering and Selection"> | [Feature Engineering and Selection](https://bookdown.org/max/FES/)<br><sub>Kuhn, Johnson</sub> | Intermediate | Free online | Encoding, transforming and selecting predictors. |
| <img src="assets/covers/mixtape.svg" width="72" alt="Causal Inference: The Mixtape"> | [Causal Inference: The Mixtape](https://mixtape.scunning.com/)<br><sub>Scott Cunningham</sub> | Intermediate | Free online | Potential outcomes, DAGs, difference-in-differences, regression discontinuity. |
| <img src="assets/covers/brave.svg" width="72" alt="Causal Inference for the Brave and True"> | [Causal Inference for the Brave and True](https://matheusfacure.github.io/python-causality-handbook/)<br><sub>Matheus Facure</sub> | Intermediate | Free online | The same causal toolkit, implemented in Python. |
| <img src="assets/covers/kohavi.svg" width="72" alt="Trustworthy Online Controlled Experiments"> | [Trustworthy Online Controlled Experiments](https://experimentguide.com/)<br><sub>Kohavi, Tang, Xu</sub> | Intermediate | Paid | Designing and analysing A/B tests at scale. |
| <img src="assets/covers/mmds.svg" width="72" alt="Mining of Massive Datasets"> | [Mining of Massive Datasets](http://www.mmds.org/)<br><sub>Leskovec, Rajaraman, Ullman</sub> | Intermediate | Free online | Hashing, streams, link analysis and recommendation at scale. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/kaggle.svg" width="150" alt="Kaggle Learn"> | [Kaggle Learn](https://www.kaggle.com/learn)<br><sub>Kaggle</sub> | Short interactive lessons on pandas, SQL, visualization and ML. |
| <img src="assets/covers/dezoom.svg" width="150" alt="Data Engineering Zoomcamp"> | [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)<br><sub>DataTalks.Club</sub> | Docker, Terraform, warehousing, Spark and Kafka. |
| <img src="assets/covers/cs246.svg" width="150" alt="CS246: Mining Massive Datasets"> | [CS246: Mining Massive Datasets](https://web.stanford.edu/class/cs246/)<br><sub>Stanford</sub> | Algorithms for large-scale data analysis. |

## 5. Classical machine learning

Classical machine learning covers models that learn from structured data: linear models, trees and ensembles, kernel methods and clustering. On tabular data these methods are still very hard to beat.

```mermaid
flowchart TB
  ML["Machine learning"] --> SUP["Supervised<br/>labelled examples"]
  ML --> UNS["Unsupervised<br/>structure without labels"]
  ML --> SSL["Self-supervised<br/>labels made from the data"]
  ML --> RLN["Reinforcement<br/>learning from rewards"]
  SUP --> REG["Regression<br/>linear, ridge, lasso"]
  SUP --> CLS["Classification<br/>logistic, SVM, k-NN"]
  SUP --> ENS["Tree ensembles<br/>random forest, gradient boosting"]
  UNS --> CLU["Clustering<br/>k-means, DBSCAN, mixtures"]
  UNS --> DR["Dimensionality reduction<br/>PCA, t-SNE, UMAP"]
  SSL --> PRE["Pre-training<br/>masked or next-token prediction"]
```

The bias-variance trade-off is the central idea of model selection. A model that is too simple misses the pattern; one that is too flexible fits the noise. Validation error, not training error, shows where the balance lies.

<p align="center"><img src="assets/charts/bias-variance.svg" alt="Polynomial fits and training versus validation error by model complexity" width="760"></p>

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/islp.svg" width="72" alt="An Introduction to Statistical Learning (Python ed.)"> | [An Introduction to Statistical Learning (Python ed.)](https://www.statlearning.com/)<br><sub>James, Witten, Hastie, Tibshirani, Taylor</sub> | Introductory | Free online | The standard first ML textbook: regression, classification, resampling, trees. |
| <img src="assets/covers/geron.svg" width="72" alt="Hands-On Machine Learning, 3rd ed."> | [Hands-On Machine Learning, 3rd ed.](https://github.com/ageron/handson-ml3)<br><sub>Aurélien Géron</sub> | Introductory | Paid, code free | Scikit-learn and Keras from end to end; the notebooks are public. |
| <img src="assets/covers/burkov.svg" width="72" alt="The Hundred-Page Machine Learning Book"> | [The Hundred-Page Machine Learning Book](https://themlbook.com/)<br><sub>Andriy Burkov</sub> | Introductory | Paid | A short overview, useful for review. |
| <img src="assets/covers/esl.svg" width="72" alt="The Elements of Statistical Learning"> | [The Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/)<br><sub>Hastie, Tibshirani, Friedman</sub> | Advanced | Free online | The mathematical treatment behind ISL. |
| <img src="assets/covers/prml.svg" width="72" alt="Pattern Recognition and Machine Learning"> | [Pattern Recognition and Machine Learning](https://www.microsoft.com/en-us/research/people/cmbishop/prml-book/)<br><sub>Christopher Bishop</sub> | Advanced | Free online | Probabilistic view of ML: graphical models, EM, variational inference. |
| <img src="assets/covers/murphy.svg" width="72" alt="Probabilistic Machine Learning, Books 1 and 2"> | [Probabilistic Machine Learning, Books 1 and 2](https://probml.github.io/pml-book/)<br><sub>Kevin Murphy</sub> | Advanced | Free online | Broad and current reference covering classical and deep methods. |
| <img src="assets/covers/uml.svg" width="72" alt="Understanding Machine Learning: From Theory to Algorithms"> | [Understanding Machine Learning: From Theory to Algorithms](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/)<br><sub>Shalev-Shwartz, Ben-David</sub> | Advanced | Free online | PAC learning, VC dimension and generalization bounds. |
| <img src="assets/covers/mlstory.svg" width="72" alt="Patterns, Predictions, and Actions"> | [Patterns, Predictions, and Actions](https://mlstory.org/)<br><sub>Hardt, Recht</sub> | Intermediate | Free online | ML with attention to datasets, benchmarks and causal questions. |
| <img src="assets/covers/molnar.svg" width="72" alt="Interpretable Machine Learning"> | [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/)<br><sub>Christoph Molnar</sub> | Intermediate | Free online | Feature importance, partial dependence, SHAP and LIME explained. |
| <img src="assets/covers/fairml.svg" width="72" alt="Fairness and Machine Learning"> | [Fairness and Machine Learning](https://fairmlbook.org/)<br><sub>Barocas, Hardt, Narayanan</sub> | Intermediate | Free online | Formal definitions of fairness and their limits. |
| <img src="assets/covers/aima.svg" width="72" alt="Artificial Intelligence: A Modern Approach, 4th ed."> | [Artificial Intelligence: A Modern Approach, 4th ed.](https://aima.cs.berkeley.edu/)<br><sub>Russell, Norvig</sub> | Intermediate | Paid | Search, logic, planning and probabilistic reasoning: AI beyond ML. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/ngml.svg" width="150" alt="Machine Learning Specialization"> | [Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction)<br><sub>DeepLearning.AI and Stanford</sub> | Andrew Ng's introduction to supervised and unsupervised learning. |
| <img src="assets/covers/mlcc.svg" width="150" alt="Machine Learning Crash Course"> | [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)<br><sub>Google</sub> | Short, practical overview with interactive exercises. |
| <img src="assets/covers/cs229.svg" width="150" alt="CS229: Machine Learning"> | [CS229: Machine Learning](https://cs229.stanford.edu/)<br><sub>Stanford</sub> | Mathematical derivations of the main ML algorithms. |
| <img src="assets/covers/mlzoom.svg" width="150" alt="Machine Learning Zoomcamp"> | [Machine Learning Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp)<br><sub>DataTalks.Club</sub> | Project-based course that ends with deployed models. |

## 6. Deep learning

Deep learning stacks many differentiable layers and trains them end to end with gradient descent. The same training loop underlies every architecture below.

```mermaid
flowchart LR
  X["Batch of data"] --> F["Forward pass"] --> L["Loss"] --> B["Backward pass<br/>gradients by chain rule"] --> U["Optimizer step<br/>SGD, Adam"] --> W["Updated weights"]
  W --> F
```

How the main architectures descend from each other:

```mermaid
flowchart TB
  P["Perceptron, 1958"] --> MLP["MLP and backprop, 1986"]
  MLP --> CNN["CNN, LeNet 1998"] --> AX["AlexNet, 2012"] --> RES["ResNet, 2015"]
  MLP --> RNN["RNN"] --> LSTM["LSTM, 1997"] --> S2S["Seq2seq, 2014"] --> ATT["Attention, 2014"]
  ATT --> TR["Transformer, 2017"]
  RES -->|residual connections| TR
  TR --> BERT["BERT, 2018<br/>encoder"]
  TR --> GPT["GPT series<br/>decoder"]
  TR --> VIT["ViT, 2020<br/>images"]
  TR --> DIT["DiT, 2022<br/>diffusion"]
  RNN --> SSM["State-space models<br/>Mamba, 2023"]
```

Activation functions add the nonlinearity. Their derivatives decide how well gradients flow back through many layers: sigmoid and tanh flatten out, which is one reason ReLU-family functions replaced them.

<p align="center"><img src="assets/charts/activation-functions.svg" alt="Sigmoid, tanh, ReLU and GELU with their derivatives" width="760"></p>

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/nielsen.svg" width="72" alt="Neural Networks and Deep Learning"> | [Neural Networks and Deep Learning](http://neuralnetworksanddeeplearning.com/)<br><sub>Michael Nielsen</sub> | Introductory | Free online | Builds backpropagation from first principles with interactive figures. |
| <img src="assets/covers/udl.svg" width="72" alt="Understanding Deep Learning"> | [Understanding Deep Learning](https://udlbook.github.io/udlbook/)<br><sub>Simon Prince</sub> | Intermediate | Free online | Current, clearly illustrated textbook covering transformers and diffusion. |
| <img src="assets/covers/d2l.svg" width="72" alt="Dive into Deep Learning"> | [Dive into Deep Learning](https://d2l.ai/)<br><sub>Zhang, Lipton, Li, Smola</sub> | Intermediate | Free online | Each concept paired with runnable PyTorch, JAX or TensorFlow code. |
| <img src="assets/covers/chollet.svg" width="72" alt="Deep Learning with Python, 3rd ed."> | [Deep Learning with Python, 3rd ed.](https://deeplearningwithpython.io/)<br><sub>Chollet, Watson</sub> | Introductory | Free online | Practical deep learning with Keras, including GPT-style models and diffusion. |
| <img src="assets/covers/bishopdl.svg" width="72" alt="Deep Learning: Foundations and Concepts"> | [Deep Learning: Foundations and Concepts](https://www.bishopbook.com/)<br><sub>Bishop, Bishop</sub> | Advanced | Paid | Rigorous modern treatment from the author of PRML. |
| <img src="assets/covers/goodfellow.svg" width="72" alt="Deep Learning"> | [Deep Learning](https://www.deeplearningbook.org/)<br><sub>Goodfellow, Bengio, Courville</sub> | Advanced | Free online | The 2016 reference; the math and regularization chapters remain useful. |
| <img src="assets/covers/lbdl.svg" width="72" alt="The Little Book of Deep Learning"> | [The Little Book of Deep Learning](https://fleuret.org/francois/lbdl.html)<br><sub>François Fleuret</sub> | Intermediate | Free online | A dense 150-page summary of the field. |
| <img src="assets/covers/alice.svg" width="72" alt="Alice&#x27;s Adventures in a Differentiable Wonderland"> | [Alice's Adventures in a Differentiable Wonderland](https://arxiv.org/abs/2404.17625)<br><sub>Simone Scardapane</sub> | Intermediate | Free online | Neural networks presented as compositions of differentiable functions. |
| <img src="assets/covers/pdlt.svg" width="72" alt="The Principles of Deep Learning Theory"> | [The Principles of Deep Learning Theory](https://arxiv.org/abs/2106.10165)<br><sub>Roberts, Yaida, Hanin</sub> | Advanced | Free online | Effective theory of wide networks at initialization and training. |
| <img src="assets/covers/edp.svg" width="72" alt="The Elements of Differentiable Programming"> | [The Elements of Differentiable Programming](https://arxiv.org/abs/2403.14606)<br><sub>Blondel, Roulet</sub> | Advanced | Free online | Automatic differentiation and differentiable programs in depth. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/zerotohero.svg" width="150" alt="Neural Networks: Zero to Hero"> | [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html)<br><sub>Andrej Karpathy</sub> | Builds autograd, language models and GPT from scratch in code. |
| <img src="assets/covers/fastai.svg" width="150" alt="Practical Deep Learning for Coders"> | [Practical Deep Learning for Coders](https://course.fast.ai/)<br><sub>fast.ai</sub> | Top-down course: train useful models first, study internals after. |
| <img src="assets/covers/dlspec.svg" width="150" alt="Deep Learning Specialization"> | [Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning)<br><sub>DeepLearning.AI</sub> | Structured coverage of networks, tuning, CNNs and sequence models. |
| <img src="assets/covers/mit6s191.svg" width="150" alt="6.S191: Introduction to Deep Learning"> | [6.S191: Introduction to Deep Learning](http://introtodeeplearning.com/)<br><sub>MIT</sub> | Compact lecture series, updated every year. |
| <img src="assets/covers/efficientml.svg" width="150" alt="6.5940: TinyML and Efficient Deep Learning"> | [6.5940: TinyML and Efficient Deep Learning](https://efficientml.ai/)<br><sub>MIT</sub> | Quantization, pruning, distillation and efficient LLM inference. |

## 7. Language models and NLP

Modern language models are decoder-only transformers trained to predict the next token, then adapted to follow instructions. The block below is repeated dozens of times in a real model.

```mermaid
flowchart TB
  T["Input tokens"] --> E["Token embeddings + positions"]
  E --> N1["LayerNorm"] --> A["Multi-head self-attention"] --> R1(("+"))
  E --> R1
  R1 --> N2["LayerNorm"] --> F["Feed-forward network"] --> R2(("+"))
  R1 --> R2
  R2 --> REP["Repeat for N blocks"] --> H["Linear layer + softmax"] --> O["Next-token probabilities"]
```

From raw text to an assistant:

```mermaid
flowchart TB
  D["Large text corpus"] --> PT["Pre-training<br/>next-token prediction"]
  PT --> BASE["Base model"]
  BASE --> SFT["Supervised fine-tuning<br/>instruction data"]
  SFT --> PREF["Preference tuning<br/>RLHF, DPO"]
  PREF --> RLV["Reinforcement learning<br/>on verifiable tasks"]
  RLV --> CHAT["Assistant model"]
  CHAT --> EVAL["Evaluation and red-teaming"]
```

Scaling laws describe how loss falls with model size and data. For a fixed compute budget, a model can be too large as well as too small; the Chinchilla fit below shows the optimum shifting as compute grows.

<p align="center"><img src="assets/charts/scaling-laws.svg" alt="Predicted loss versus model size for three compute budgets" width="760"></p>

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/slp.svg" width="72" alt="Speech and Language Processing, 3rd ed. draft"> | [Speech and Language Processing, 3rd ed. draft](https://web.stanford.edu/~jurafsky/slp3/)<br><sub>Jurafsky, Martin</sub> | Intermediate | Free online | The standard NLP textbook, updated for transformers and LLMs. |
| <img src="assets/covers/nlptrans.svg" width="72" alt="Natural Language Processing with Transformers"> | [Natural Language Processing with Transformers](https://github.com/nlp-with-transformers/notebooks)<br><sub>Tunstall, von Werra, Wolf</sub> | Intermediate | Paid, code free | Applied NLP with the Hugging Face ecosystem. |
| <img src="assets/covers/llmscratch.svg" width="72" alt="Build a Large Language Model (From Scratch)"> | [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch)<br><sub>Sebastian Raschka</sub> | Intermediate | Paid, code free | Tokenizer, attention, pre-training and fine-tuning of a GPT-style model, step by step. |
| <img src="assets/covers/handsonllm.svg" width="72" alt="Hands-On Large Language Models"> | [Hands-On Large Language Models](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models)<br><sub>Alammar, Grootendorst</sub> | Introductory | Paid, code free | Visual explanations of embeddings, attention and LLM use cases. |
| <img src="assets/covers/fllm.svg" width="72" alt="Foundations of Large Language Models"> | [Foundations of Large Language Models](https://arxiv.org/abs/2501.09223)<br><sub>Xiao, Zhu</sub> | Intermediate | Free online | Pre-training, generation, prompting and alignment. |
| <img src="assets/covers/rlhfbook.svg" width="72" alt="Reinforcement Learning from Human Feedback"> | [Reinforcement Learning from Human Feedback](https://rlhfbook.com/)<br><sub>Nathan Lambert</sub> | Advanced | Free online | Reward models, PPO, DPO and the rest of post-training. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/cs224n.svg" width="150" alt="CS224n: NLP with Deep Learning"> | [CS224n: NLP with Deep Learning](https://web.stanford.edu/class/cs224n/)<br><sub>Stanford</sub> | Word vectors to transformers and LLMs. |
| <img src="assets/covers/cs336.svg" width="150" alt="CS336: Language Modeling from Scratch"> | [CS336: Language Modeling from Scratch](https://stanford-cs336.github.io/)<br><sub>Stanford</sub> | Data, tokenization, architecture, training and alignment of an LLM. |
| <img src="assets/covers/cs25.svg" width="150" alt="CS25: Transformers United"> | [CS25: Transformers United](https://web.stanford.edu/class/cs25/)<br><sub>Stanford</sub> | Seminar talks by researchers working on transformers. |

## 8. Computer vision

Computer vision models map pixels to features and features to answers at increasing levels of detail: what is in the image, where it is, and which pixels belong to it.

```mermaid
flowchart LR
  IMG["Image"] --> BB["Backbone<br/>CNN or ViT"] --> FEAT["Features"]
  FEAT --> C1["Classification<br/>what is in the image"]
  FEAT --> C2["Detection<br/>boxes: YOLO, Faster R-CNN"]
  FEAT --> C3["Segmentation<br/>pixel masks: U-Net, SAM"]
  TXT["Text"] --> TE["Text encoder"]
  FEAT -.-> CLIP["Shared image-text space<br/>CLIP"]
  TE -.-> CLIP
```

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/visionbook.svg" width="72" alt="Foundations of Computer Vision"> | [Foundations of Computer Vision](https://visionbook.mit.edu/)<br><sub>Torralba, Isola, Freeman</sub> | Intermediate | Free online | Modern computer vision from image formation to deep models. |
| <img src="assets/covers/szeliski.svg" width="72" alt="Computer Vision: Algorithms and Applications, 2nd ed."> | [Computer Vision: Algorithms and Applications, 2nd ed.](https://szeliski.org/Book/)<br><sub>Richard Szeliski</sub> | Intermediate | Free online | Geometry, features, stereo and recognition. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/cs231n.svg" width="150" alt="CS231n: Deep Learning for Computer Vision"> | [CS231n: Deep Learning for Computer Vision](https://cs231n.stanford.edu/)<br><sub>Stanford</sub> | CNNs, detection, segmentation and vision transformers. |

## 9. Generative models

Generative models learn the distribution of the data so they can sample new examples. The families differ in how they make that distribution tractable.

```mermaid
flowchart TB
  G["Generative models<br/>learn p(x)"] --> AR["Autoregressive<br/>GPT, PixelCNN"]
  G --> VAE["Variational autoencoders<br/>latent variables, ELBO"]
  G --> GAN["GANs<br/>generator vs discriminator"]
  G --> FLOW["Normalizing flows<br/>invertible maps"]
  G --> DIFF["Diffusion<br/>learn to reverse noise"]
  VAE --> LDM["Latent diffusion"]
  DIFF --> LDM
  DIFF --> FM["Flow matching"]
  FLOW --> FM
```

A diffusion model is trained on a fixed forward process that adds noise step by step. Below, a two-moons dataset is noised with the standard linear schedule from the DDPM paper; generation runs the learned process in reverse.

<p align="center"><img src="assets/charts/diffusion-forward.svg" alt="Two-moons data progressively turned into Gaussian noise" width="760"></p>

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/cs236.svg" width="150" alt="CS236: Deep Generative Models"> | [CS236: Deep Generative Models](https://deepgenerativemodels.github.io/)<br><sub>Stanford</sub> | Autoregressive models, VAEs, GANs, flows and diffusion. |

## 10. Reinforcement learning

In reinforcement learning an agent learns from rewards it receives for its own actions, with no labelled answers.

```mermaid
flowchart LR
  AG["Agent<br/>policy"] -->|action| ENV["Environment"]
  ENV -->|next state and reward| AG
```

```mermaid
flowchart TB
  RLM["RL methods"] --> MF["Model-free"]
  RLM --> MB["Model-based<br/>AlphaZero, MuZero"]
  MF --> VB["Value-based<br/>Q-learning, DQN"]
  MF --> PG["Policy gradient<br/>REINFORCE, PPO"]
  VB --> AC["Actor-critic<br/>A3C, SAC"]
  PG --> AC
```

The basic tension is exploration versus exploitation. On the classic 10-armed bandit, a purely greedy agent locks onto an early choice, while agents that explore a little find better arms.

<p align="center"><img src="assets/charts/bandit-exploration.svg" alt="Average reward for epsilon-greedy agents with three exploration rates" width="760"></p>

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/sutton.svg" width="72" alt="Reinforcement Learning: An Introduction, 2nd ed."> | [Reinforcement Learning: An Introduction, 2nd ed.](http://incompleteideas.net/book/the-book-2nd.html)<br><sub>Sutton, Barto</sub> | Intermediate | Free online | Bandits, MDPs, temporal-difference learning and policy gradients. |
| <img src="assets/covers/adm.svg" width="72" alt="Algorithms for Decision Making"> | [Algorithms for Decision Making](https://algorithmsbook.com/)<br><sub>Kochenderfer, Wheeler, Wray</sub> | Advanced | Free online | Planning and decisions under uncertainty, with algorithms in Julia. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/silver.svg" width="150" alt="Reinforcement Learning Course"> | [Reinforcement Learning Course](https://www.davidsilver.uk/teaching/)<br><sub>David Silver, UCL</sub> | MDPs, dynamic programming, TD learning and policy gradients. |
| <img src="assets/covers/cs285.svg" width="150" alt="CS285: Deep Reinforcement Learning"> | [CS285: Deep Reinforcement Learning](https://rail.eecs.berkeley.edu/deeprlcourse/)<br><sub>UC Berkeley</sub> | Policy gradients, actor-critic, model-based and offline RL. |
| <img src="assets/covers/cs234.svg" width="150" alt="CS234: Reinforcement Learning"> | [CS234: Reinforcement Learning](https://web.stanford.edu/class/cs234/)<br><sub>Stanford</sub> | RL foundations through to RL for language models. |
| <img src="assets/covers/spinningup.svg" width="150" alt="Spinning Up in Deep RL"> | [Spinning Up in Deep RL](https://spinningup.openai.com/)<br><sub>OpenAI</sub> | Explanations and reference implementations of key algorithms. |

## 11. Graph learning

Graph neural networks learn from data defined by relationships: molecules, social networks, knowledge graphs. Each layer lets a node gather messages from its neighbours.

```mermaid
flowchart LR
  N1["Neighbour 1"] -->|message| AGG["Aggregate<br/>sum, mean or attention"]
  N2["Neighbour 2"] -->|message| AGG
  N3["Neighbour 3"] -->|message| AGG
  SELF["Node state"] --> UPD["Update"]
  AGG --> UPD --> NEW["New node state"]
```

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/grl.svg" width="72" alt="Graph Representation Learning"> | [Graph Representation Learning](https://www.cs.mcgill.ca/~wlh/grl_book/)<br><sub>William Hamilton</sub> | Intermediate | Free online | Node embeddings, graph neural networks and generative graph models. |
| <img src="assets/covers/gdl.svg" width="72" alt="Geometric Deep Learning"> | [Geometric Deep Learning](https://arxiv.org/abs/2104.13478)<br><sub>Bronstein, Bruna, Cohen, Veličković</sub> | Advanced | Free online | Symmetry and invariance as a common framework for CNNs, GNNs and transformers. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/cs224w.svg" width="150" alt="CS224W: Machine Learning with Graphs"> | [CS224W: Machine Learning with Graphs](https://web.stanford.edu/class/cs224w/)<br><sub>Stanford</sub> | Graph neural networks, knowledge graphs and recommendation. |

## 12. LLM applications: retrieval and agents

Most real LLM systems combine a model with retrieval, tools and evaluation. Retrieval-augmented generation grounds answers in your own documents; agents let the model act in a loop.

```mermaid
flowchart TB
  subgraph Indexing
    DOCS["Documents"] --> CH["Split into chunks"] --> EM["Embed"] --> VDB[("Vector index")]
  end
  subgraph Answering
    Q["Question"] --> QE["Embed question"] --> RET["Retrieve top-k chunks"]
    RET --> RR["Rerank"] --> PR["Prompt: question + context"] --> LLM["LLM"] --> ANS["Answer with sources"]
  end
  VDB --> RET
```

```mermaid
flowchart LR
  G["Goal"] --> TH["Reason and plan"]
  TH --> ACT["Act<br/>call a tool"]
  ACT --> OBS["Observe the result"]
  OBS --> MEM["Update memory"]
  MEM --> TH
  TH -->|task complete| OUT["Final answer"]
```

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/aieng.svg" width="72" alt="AI Engineering"> | AI Engineering<br><sub>Chip Huyen</sub> | Intermediate | Paid | Building applications on foundation models: evaluation, RAG, agents, fine-tuning. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/hflearn.svg" width="150" alt="Hugging Face Learn"> | [Hugging Face Learn](https://huggingface.co/learn)<br><sub>Hugging Face</sub> | Courses on LLMs, agents, diffusion, audio and deep RL. |
| <img src="assets/covers/llmagents.svg" width="150" alt="LLM Agents MOOC"> | [LLM Agents MOOC](https://llmagents-learning.org/)<br><sub>UC Berkeley</sub> | Reasoning, planning, tool use and agent evaluation. |
| <img src="assets/covers/dlaishort.svg" width="150" alt="Short Courses"> | [Short Courses](https://www.deeplearning.ai/short-courses/)<br><sub>DeepLearning.AI</sub> | One-to-two-hour courses on RAG, agents, evaluation and fine-tuning. |
| <img src="assets/covers/anthropiccourses.svg" width="150" alt="Anthropic Courses"> | [Anthropic Courses](https://github.com/anthropics/courses)<br><sub>Anthropic</sub> | Prompt engineering and tool use, as notebooks. |
| <img src="assets/covers/llmzoom.svg" width="150" alt="LLM Zoomcamp"> | [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)<br><sub>DataTalks.Club</sub> | Build and evaluate a RAG application. |

## 13. MLOps and ML systems

A model is only useful once it runs reliably for real users. MLOps covers the system around the model: data pipelines, tracking, deployment and monitoring.

```mermaid
flowchart TB
  DATA["Data pipelines<br/>ingest, validate"] --> FE["Features"] --> TRN["Training<br/>experiment tracking"] --> REG["Model registry"] --> DEP["Deployment<br/>batch, API, edge"] --> MON["Monitoring<br/>drift, latency, quality"]
  MON -->|retraining trigger| DATA
```

**Books**

| Cover | Book | Level | Access | About |
|:-:|---|---|---|---|
| <img src="assets/covers/dmls.svg" width="72" alt="Designing Machine Learning Systems"> | Designing Machine Learning Systems<br><sub>Chip Huyen</sub> | Intermediate | Paid | Data, features, deployment and monitoring of production ML. |
| <img src="assets/covers/ddia.svg" width="72" alt="Designing Data-Intensive Applications"> | [Designing Data-Intensive Applications](https://dataintensive.net/)<br><sub>Martin Kleppmann</sub> | Intermediate | Paid | Storage, replication, partitioning and stream processing. |
| <img src="assets/covers/fde.svg" width="72" alt="Fundamentals of Data Engineering"> | Fundamentals of Data Engineering<br><sub>Reis, Housley</sub> | Introductory | Paid | The data engineering lifecycle and its main architectures. |
| <img src="assets/covers/rulesml.svg" width="72" alt="Rules of Machine Learning"> | [Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml)<br><sub>Martin Zinkevich</sub> | Introductory | Free online | Practical guidance from production ML at Google. |

**Courses**

| | Course | About |
|:-:|---|---|
| <img src="assets/covers/madewithml.svg" width="150" alt="Made With ML"> | [Made With ML](https://madewithml.com/)<br><sub>Goku Mohandas</sub> | Design, develop, deploy and iterate on ML systems. |
| <img src="assets/covers/mlopszoom.svg" width="150" alt="MLOps Zoomcamp"> | [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)<br><sub>DataTalks.Club</sub> | Experiment tracking, orchestration, deployment and monitoring. |
| <img src="assets/covers/fsdl.svg" width="150" alt="Full Stack Deep Learning"> | [Full Stack Deep Learning](https://fullstackdeeplearning.com/)<br><sub>FSDL</sub> | Taking deep learning projects into production. |

## Research papers in chronological order

Reading these in order shows how each idea made the next one possible.

```mermaid
flowchart TB
  subgraph E1["Foundations"]
    direction LR
    a1["1948<br/>Information theory"] --> a2["1958<br/>Perceptron"] --> a3["1986<br/>Backpropagation"] --> a4["1997<br/>LSTM"] --> a5["1998<br/>Convolutional nets"]
  end
  subgraph E2["Deep learning"]
    direction LR
    b1["2012<br/>AlexNet"] --> b2["2013<br/>word2vec, VAEs"] --> b3["2014<br/>GANs, Adam, attention"] --> b4["2015<br/>ResNet"] --> b5["2016<br/>AlphaGo"]
  end
  subgraph E3["Transformers"]
    direction LR
    c1["2017<br/>Transformer"] --> c2["2018<br/>BERT, GPT"] --> c3["2019<br/>GPT-2, T5"] --> c4["2020<br/>GPT-3, diffusion, RAG"] --> c5["2021<br/>CLIP, LoRA"]
  end
  subgraph E4["Assistants and reasoning"]
    direction LR
    d1["2022<br/>InstructGPT, chain of thought"] --> d2["2023<br/>Open models, DPO"] --> d3["2024<br/>Mixture of experts at scale"] --> d4["2025<br/>Reasoning through RL"]
  end
  E1 --> E2 --> E3 --> E4
```

### Foundations, 1948 to 2011

| Year | Paper | Contribution |
|:-:|---|---|
| 1948 | [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)<br><sub>Shannon</sub> | Defines entropy, the basis of cross-entropy loss. |
| 1950 | [Computing Machinery and Intelligence](https://doi.org/10.1093/mind/LIX.236.433)<br><sub>Turing</sub> | Frames the question of machine intelligence. |
| 1958 | [The Perceptron](https://doi.org/10.1037/h0042519)<br><sub>Rosenblatt</sub> | First trainable artificial neuron. |
| 1986 | [Learning Representations by Back-Propagating Errors](https://doi.org/10.1038/323533a0)<br><sub>Rumelhart, Hinton, Williams</sub> | Backpropagation for multi-layer networks. |
| 1989 | [Approximation by Superpositions of a Sigmoidal Function](https://doi.org/10.1007/BF02551274)<br><sub>Cybenko</sub> | Universal approximation theorem. |
| 1995 | [Support-Vector Networks](https://doi.org/10.1007/BF00994018)<br><sub>Cortes, Vapnik</sub> | Support vector machines. |
| 1997 | [Long Short-Term Memory](https://www.bioinf.jku.at/publications/older/2604.pdf)<br><sub>Hochreiter, Schmidhuber</sub> | Gated recurrence that preserves gradients over long sequences. |
| 1998 | [Gradient-Based Learning Applied to Document Recognition](http://yann.lecun.com/exdb/publis/pdf/lecun-01a.pdf)<br><sub>LeCun et al.</sub> | Convolutional networks (LeNet). |
| 2001 | [Random Forests](https://doi.org/10.1023/A:1010933404324)<br><sub>Breiman</sub> | Bagged decision trees with random feature subsets. |
| 2001 | [Statistical Modeling: The Two Cultures](https://doi.org/10.1214/ss/1009213726)<br><sub>Breiman</sub> | Contrasts inference-driven and prediction-driven modelling. |
| 2003 | [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html)<br><sub>Bengio et al.</sub> | Learned word embeddings inside a neural language model. |
| 2008 | [Visualizing Data using t-SNE](https://www.jmlr.org/papers/v9/vandermaaten08a.html)<br><sub>van der Maaten, Hinton</sub> | Nonlinear embedding for visualization. |
| 2010 | [Understanding the Difficulty of Training Deep Feedforward Neural Networks](https://proceedings.mlr.press/v9/glorot10a.html)<br><sub>Glorot, Bengio</sub> | Weight initialization and signal propagation. |

### Deep learning takes over, 2012 to 2016

| Year | Paper | Contribution |
|:-:|---|---|
| 2012 | [ImageNet Classification with Deep Convolutional Neural Networks](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html)<br><sub>Krizhevsky, Sutskever, Hinton</sub> | AlexNet: GPU-trained CNN that won ImageNet by a wide margin. |
| 2012 | [A Few Useful Things to Know about Machine Learning](https://doi.org/10.1145/2347736.2347755)<br><sub>Domingos</sub> | Practical lessons on generalization and features. |
| 2013 | [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781)<br><sub>Mikolov et al.</sub> | word2vec. |
| 2013 | [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114)<br><sub>Kingma, Welling</sub> | Variational autoencoders and the reparameterization trick. |
| 2013 | [Playing Atari with Deep Reinforcement Learning](https://arxiv.org/abs/1312.5602)<br><sub>Mnih et al.</sub> | Deep Q-networks from pixels. |
| 2014 | [GloVe: Global Vectors for Word Representation](https://nlp.stanford.edu/pubs/glove.pdf)<br><sub>Pennington, Socher, Manning</sub> | Word vectors from co-occurrence statistics. |
| 2014 | [Generative Adversarial Networks](https://arxiv.org/abs/1406.2661)<br><sub>Goodfellow et al.</sub> | Generator and discriminator trained against each other. |
| 2014 | [Dropout](https://jmlr.org/papers/v15/srivastava14a.html)<br><sub>Srivastava et al.</sub> | Randomly dropping units as regularization. |
| 2014 | [Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980)<br><sub>Kingma, Ba</sub> | Adaptive moment estimation; the common default optimizer. |
| 2014 | [Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215)<br><sub>Sutskever, Vinyals, Le</sub> | Encoder-decoder for translation. |
| 2014 | [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473)<br><sub>Bahdanau, Cho, Bengio</sub> | Introduces the attention mechanism. |
| 2014 | [Very Deep Convolutional Networks for Large-Scale Image Recognition](https://arxiv.org/abs/1409.1556)<br><sub>Simonyan, Zisserman</sub> | VGG: depth with small filters. |
| 2014 | [Going Deeper with Convolutions](https://arxiv.org/abs/1409.4842)<br><sub>Szegedy et al.</sub> | Inception modules. |
| 2015 | [Batch Normalization](https://arxiv.org/abs/1502.03167)<br><sub>Ioffe, Szegedy</sub> | Normalizing activations to stabilize training. |
| 2015 | [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531)<br><sub>Hinton, Vinyals, Dean</sub> | Training small models on a large model's outputs. |
| 2015 | [U-Net](https://arxiv.org/abs/1505.04597)<br><sub>Ronneberger, Fischer, Brox</sub> | Encoder-decoder with skips for segmentation; later used in diffusion. |
| 2015 | [Faster R-CNN](https://arxiv.org/abs/1506.01497)<br><sub>Ren et al.</sub> | Region proposal networks for detection. |
| 2015 | [You Only Look Once](https://arxiv.org/abs/1506.02640)<br><sub>Redmon et al.</sub> | Single-pass real-time detection. |
| 2015 | [Human-Level Control through Deep Reinforcement Learning](https://doi.org/10.1038/nature14236)<br><sub>Mnih et al.</sub> | DQN results across 49 Atari games. |
| 2015 | [Deep Learning](https://doi.org/10.1038/nature14539)<br><sub>LeCun, Bengio, Hinton</sub> | Review of the field in Nature. |
| 2015 | [Hidden Technical Debt in Machine Learning Systems](https://proceedings.neurips.cc/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf)<br><sub>Sculley et al.</sub> | Maintenance costs specific to ML in production. |
| 2015 | [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385)<br><sub>He et al.</sub> | Residual connections, now used in most deep architectures. |
| 2016 | [Mastering the Game of Go with Deep Neural Networks and Tree Search](https://doi.org/10.1038/nature16961)<br><sub>Silver et al.</sub> | AlphaGo: learned policy and value networks with search. |
| 2016 | [XGBoost: A Scalable Tree Boosting System](https://arxiv.org/abs/1603.02754)<br><sub>Chen, Guestrin</sub> | Gradient boosting widely used on tabular data. |
| 2016 | [Why Should I Trust You?](https://arxiv.org/abs/1602.04938)<br><sub>Ribeiro, Singh, Guestrin</sub> | LIME: local explanations of predictions. |
| 2016 | [Layer Normalization](https://arxiv.org/abs/1607.06450)<br><sub>Ba, Kiros, Hinton</sub> | Per-example normalization used in transformers. |
| 2016 | [Semi-Supervised Classification with Graph Convolutional Networks](https://arxiv.org/abs/1609.02907)<br><sub>Kipf, Welling</sub> | Graph convolutional networks. |
| 2016 | [Understanding Deep Learning Requires Rethinking Generalization](https://arxiv.org/abs/1611.03530)<br><sub>Zhang et al.</sub> | Networks can fit random labels, which challenges classical theory. |

### Transformers, 2017 to 2019

| Year | Paper | Contribution |
|:-:|---|---|
| 2017 | [Outrageously Large Neural Networks](https://arxiv.org/abs/1701.06538)<br><sub>Shazeer et al.</sub> | Sparsely gated mixture of experts. |
| 2017 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762)<br><sub>Vaswani et al.</sub> | The transformer architecture. |
| 2017 | [Deep Reinforcement Learning from Human Preferences](https://arxiv.org/abs/1706.03741)<br><sub>Christiano et al.</sub> | Learning a reward model from human comparisons. |
| 2017 | [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347)<br><sub>Schulman et al.</sub> | Stable policy gradient method, later used for RLHF. |
| 2017 | [A Unified Approach to Interpreting Model Predictions](https://arxiv.org/abs/1705.07874)<br><sub>Lundberg, Lee</sub> | SHAP values. |
| 2017 | [Mask R-CNN](https://arxiv.org/abs/1703.06870)<br><sub>He et al.</sub> | Instance segmentation. |
| 2017 | [Graph Attention Networks](https://arxiv.org/abs/1710.10903)<br><sub>Veličković et al.</sub> | Attention over graph neighbourhoods. |
| 2017 | [Mastering Chess and Shogi by Self-Play](https://arxiv.org/abs/1712.01815)<br><sub>Silver et al.</sub> | AlphaZero. |
| 2018 | [Deep Contextualized Word Representations](https://arxiv.org/abs/1802.05365)<br><sub>Peters et al.</sub> | ELMo: context-dependent embeddings. |
| 2018 | [UMAP](https://arxiv.org/abs/1802.03426)<br><sub>McInnes, Healy, Melville</sub> | Fast manifold-based dimensionality reduction. |
| 2018 | [The Lottery Ticket Hypothesis](https://arxiv.org/abs/1803.03635)<br><sub>Frankle, Carbin</sub> | Sparse subnetworks that train well from initialization. |
| 2018 | [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)<br><sub>Gebru et al.</sub> | Standard documentation for datasets. |
| 2018 | [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)<br><sub>Mitchell et al.</sub> | Standard documentation for models. |
| 2018 | [Improving Language Understanding by Generative Pre-Training](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)<br><sub>Radford et al.</sub> | GPT-1: pre-train a decoder, then fine-tune. |
| 2018 | [Neural Tangent Kernel](https://arxiv.org/abs/1806.07572)<br><sub>Jacot, Gabriel, Hongler</sub> | Infinite-width networks behave like kernel methods. |
| 2018 | [BERT](https://arxiv.org/abs/1810.04805)<br><sub>Devlin et al.</sub> | Masked-language-model pre-training of encoders. |
| 2018 | [A Style-Based Generator Architecture for GANs](https://arxiv.org/abs/1812.04948)<br><sub>Karras, Laine, Aila</sub> | StyleGAN. |
| 2019 | [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)<br><sub>Radford et al.</sub> | GPT-2: zero-shot task performance from scale. |
| 2019 | [The Bitter Lesson (essay)](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)<br><sub>Sutton</sub> | Argues that general methods using more compute win over time. |
| 2019 | [RoBERTa](https://arxiv.org/abs/1907.11692)<br><sub>Liu et al.</sub> | Shows how much training choices affect BERT. |
| 2019 | [Sentence-BERT](https://arxiv.org/abs/1908.10084)<br><sub>Reimers, Gurevych</sub> | Sentence embeddings for semantic search. |
| 2019 | [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](https://arxiv.org/abs/1910.10683)<br><sub>Raffel et al.</sub> | T5. |
| 2019 | [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265)<br><sub>Schrittwieser et al.</sub> | MuZero. |
| 2019 | [Deep Double Descent](https://arxiv.org/abs/1912.02292)<br><sub>Nakkiran et al.</sub> | Test error can fall again past the interpolation point. |

### Scale and foundation models, 2020 to 2022

| Year | Paper | Contribution |
|:-:|---|---|
| 2020 | [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361)<br><sub>Kaplan et al.</sub> | Loss follows power laws in parameters, data and compute. |
| 2020 | [A Simple Framework for Contrastive Learning of Visual Representations](https://arxiv.org/abs/2002.05709)<br><sub>Chen et al.</sub> | SimCLR. |
| 2020 | [NeRF](https://arxiv.org/abs/2003.08934)<br><sub>Mildenhall et al.</sub> | Neural radiance fields for 3D scenes. |
| 2020 | [Dense Passage Retrieval for Open-Domain Question Answering](https://arxiv.org/abs/2004.04906)<br><sub>Karpukhin et al.</sub> | Learned dense retrieval. |
| 2020 | [ColBERT](https://arxiv.org/abs/2004.12832)<br><sub>Khattab, Zaharia</sub> | Late-interaction retrieval. |
| 2020 | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)<br><sub>Lewis et al.</sub> | Combines a retriever with a generator. |
| 2020 | [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)<br><sub>Brown et al.</sub> | GPT-3 and in-context learning. |
| 2020 | [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239)<br><sub>Ho, Jain, Abbeel</sub> | Practical diffusion models for images. |
| 2020 | [wav2vec 2.0](https://arxiv.org/abs/2006.11477)<br><sub>Baevski et al.</sub> | Self-supervised speech representations. |
| 2020 | [Learning to Summarize from Human Feedback](https://arxiv.org/abs/2009.01325)<br><sub>Stiennon et al.</sub> | RLHF applied to language generation. |
| 2020 | [An Image is Worth 16x16 Words](https://arxiv.org/abs/2010.11929)<br><sub>Dosovitskiy et al.</sub> | Vision Transformer (ViT). |
| 2020 | [Score-Based Generative Modeling through Stochastic Differential Equations](https://arxiv.org/abs/2011.13456)<br><sub>Song et al.</sub> | Continuous-time view of diffusion. |
| 2021 | [Switch Transformers](https://arxiv.org/abs/2101.03961)<br><sub>Fedus, Zoph, Shazeer</sub> | Simplified mixture-of-experts at large scale. |
| 2021 | [Learning Transferable Visual Models from Natural Language Supervision](https://arxiv.org/abs/2103.00020)<br><sub>Radford et al.</sub> | CLIP: joint image and text embeddings. |
| 2021 | [RoFormer](https://arxiv.org/abs/2104.09864)<br><sub>Su et al.</sub> | Rotary position embeddings (RoPE). |
| 2021 | [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)<br><sub>Hu et al.</sub> | Fine-tuning through small low-rank updates. |
| 2021 | [Decision Transformer](https://arxiv.org/abs/2106.01345)<br><sub>Chen et al.</sub> | Reinforcement learning as sequence modelling. |
| 2021 | [Highly Accurate Protein Structure Prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2)<br><sub>Jumper et al.</sub> | Protein structure prediction. |
| 2021 | [Masked Autoencoders Are Scalable Vision Learners](https://arxiv.org/abs/2111.06377)<br><sub>He et al.</sub> | Masked image modelling. |
| 2021 | [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html)<br><sub>Elhage et al.</sub> | Reverse-engineering attention-only transformers. |
| 2021 | [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752)<br><sub>Rombach et al.</sub> | Diffusion in a compressed latent space (Stable Diffusion). |
| 2022 | [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)<br><sub>Wei et al.</sub> | Intermediate reasoning steps improve answers. |
| 2022 | [Grokking](https://arxiv.org/abs/2201.02177)<br><sub>Power et al.</sub> | Generalization long after the training set is fit. |
| 2022 | [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155)<br><sub>Ouyang et al.</sub> | InstructGPT: SFT plus RLHF. |
| 2022 | [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556)<br><sub>Hoffmann et al.</sub> | Chinchilla: scale data together with parameters. |
| 2022 | [Self-Consistency Improves Chain of Thought Reasoning](https://arxiv.org/abs/2203.11171)<br><sub>Wang et al.</sub> | Sample several reasoning paths and vote. |
| 2022 | [PaLM](https://arxiv.org/abs/2204.02311)<br><sub>Chowdhery et al.</sub> | Scaling a dense model to 540B parameters. |
| 2022 | [Flamingo](https://arxiv.org/abs/2204.14198)<br><sub>Alayrac et al.</sub> | Few-shot vision-language model. |
| 2022 | [FlashAttention](https://arxiv.org/abs/2205.14135)<br><sub>Dao et al.</sub> | Exact attention with far less memory traffic. |
| 2022 | [Emergent Abilities of Large Language Models](https://arxiv.org/abs/2206.07682)<br><sub>Wei et al.</sub> | Abilities that appear only beyond some scale. |
| 2022 | [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598)<br><sub>Ho, Salimans</sub> | Trading diversity for fidelity in conditional diffusion. |
| 2022 | [Why Do Tree-Based Models Still Outperform Deep Learning on Tabular Data?](https://arxiv.org/abs/2207.08815)<br><sub>Grinsztajn, Oyallon, Varoquaux</sub> | Benchmark and explanation for tabular data. |
| 2022 | [Toy Models of Superposition](https://transformer-circuits.pub/2022/toy_model/index.html)<br><sub>Elhage et al.</sub> | How networks store more features than dimensions. |
| 2022 | [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)<br><sub>Yao et al.</sub> | Interleaving reasoning with tool calls. |
| 2022 | [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)<br><sub>Leviathan, Kalman, Matias</sub> | A small model drafts, the large model verifies. |
| 2022 | [Constitutional AI](https://arxiv.org/abs/2212.08073)<br><sub>Bai et al.</sub> | Alignment using AI feedback guided by written principles. |
| 2022 | [Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356)<br><sub>Radford et al.</sub> | Whisper. |
| 2022 | [Scalable Diffusion Models with Transformers](https://arxiv.org/abs/2212.09748)<br><sub>Peebles, Xie</sub> | Diffusion Transformer (DiT). |

### Language models, reasoning and agents, 2023 to 2025

| Year | Paper | Contribution |
|:-:|---|---|
| 2023 | [LLaMA](https://arxiv.org/abs/2302.13971)<br><sub>Touvron et al.</sub> | Openly released foundation models. |
| 2023 | [Toolformer](https://arxiv.org/abs/2302.04761)<br><sub>Schick et al.</sub> | Language models that learn when to call tools. |
| 2023 | [Reflexion](https://arxiv.org/abs/2303.11366)<br><sub>Shinn et al.</sub> | Agents that improve through verbal self-feedback. |
| 2023 | [Segment Anything](https://arxiv.org/abs/2304.02643)<br><sub>Kirillov et al.</sub> | Promptable segmentation model. |
| 2023 | [Generative Agents](https://arxiv.org/abs/2304.03442)<br><sub>Park et al.</sub> | Agents with memory and planning in a simulated town. |
| 2023 | [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485)<br><sub>Liu et al.</sub> | LLaVA. |
| 2023 | [Tree of Thoughts](https://arxiv.org/abs/2305.10601)<br><sub>Yao et al.</sub> | Search over intermediate reasoning steps. |
| 2023 | [GQA: Training Generalized Multi-Query Transformer Models](https://arxiv.org/abs/2305.13245)<br><sub>Ainslie et al.</sub> | Grouped-query attention for faster inference. |
| 2023 | [QLoRA](https://arxiv.org/abs/2305.14314)<br><sub>Dettmers et al.</sub> | Fine-tuning quantized models with LoRA. |
| 2023 | [Voyager](https://arxiv.org/abs/2305.16291)<br><sub>Wang et al.</sub> | An agent that builds a skill library in Minecraft. |
| 2023 | [Direct Preference Optimization](https://arxiv.org/abs/2305.18290)<br><sub>Rafailov et al.</sub> | Preference tuning without a separate reward model or RL loop. |
| 2023 | [Llama 2](https://arxiv.org/abs/2307.09288)<br><sub>Touvron et al.</sub> | Open chat models and their safety tuning. |
| 2023 | [Lost in the Middle](https://arxiv.org/abs/2307.03172)<br><sub>Liu et al.</sub> | Models use information at the ends of long contexts best. |
| 2023 | [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180)<br><sub>Kwon et al.</sub> | vLLM. |
| 2023 | [Mistral 7B](https://arxiv.org/abs/2310.06825)<br><sub>Jiang et al.</sub> | Small model with sliding-window attention. |
| 2023 | [SWE-bench](https://arxiv.org/abs/2310.06770)<br><sub>Jimenez et al.</sub> | Evaluating models on real GitHub issues. |
| 2023 | [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)<br><sub>Gu, Dao</sub> | State-space alternative to attention. |
| 2024 | [Mixtral of Experts](https://arxiv.org/abs/2401.04088)<br><sub>Jiang et al.</sub> | Open sparse mixture-of-experts model. |
| 2024 | [From Local to Global: A Graph RAG Approach](https://arxiv.org/abs/2404.16130)<br><sub>Edge et al.</sub> | Retrieval over an LLM-built knowledge graph. |
| 2024 | [Scaling Monosemanticity](https://transformer-circuits.pub/2024/scaling-monosemanticity/)<br><sub>Templeton et al.</sub> | Interpretable features extracted from a production model. |
| 2024 | [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783)<br><sub>Llama Team</sub> | Detailed account of a modern training pipeline. |
| 2024 | [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)<br><sub>DeepSeek-AI</sub> | Efficient large-scale MoE training. |
| 2025 | [DeepSeek-R1](https://arxiv.org/abs/2501.12948)<br><sub>DeepSeek-AI</sub> | Reasoning learned through reinforcement learning. |

Newer work: [Hugging Face Papers](https://huggingface.co/papers) and [alphaXiv](https://www.alphaxiv.org/) track recent preprints.

## Papers by topic

Shortcuts into the timeline above.

| Topic | Papers |
|---|---|
| Data science | [Tidy Data](https://doi.org/10.18637/jss.v059.i10) · The Two Cultures · Random Forests · XGBoost · [CatBoost](https://arxiv.org/abs/1706.09516) · Tree models on tabular data · [TabPFN](https://arxiv.org/abs/2207.01848) · SHAP · LIME · [Forecasting at Scale](https://doi.org/10.7287/peerj.preprints.3190v2) |
| Retrieval | [HNSW](https://arxiv.org/abs/1603.09320) · Sentence-BERT · DPR · ColBERT · RAG · Lost in the Middle · Graph RAG |
| Agents | ReAct · Toolformer · Reflexion · Generative Agents · Voyager · SWE-bench |
| Alignment and post-training | Human preferences (2017) · Summarize from feedback · InstructGPT · Constitutional AI · DPO · DeepSeek-R1 |
| Efficiency | Distillation · LoRA · QLoRA · FlashAttention · GQA · Speculative decoding · PagedAttention · Mixture of experts |
| Generative models | VAE · GAN · [DCGAN](https://arxiv.org/abs/1511.06434) · StyleGAN · DDPM · Score SDE · Classifier-free guidance · Latent diffusion · DiT |
| Reinforcement learning | DQN · [TRPO](https://arxiv.org/abs/1502.05477) · [A3C](https://arxiv.org/abs/1602.01783) · [DDPG](https://arxiv.org/abs/1509.02971) · PPO · [SAC](https://arxiv.org/abs/1801.01290) · AlphaGo · AlphaZero · MuZero |
| Theory and interpretability | Rethinking generalization · Neural tangent kernel · Lottery ticket · Double descent · Grokking · Transformer circuits · Superposition · Scaling monosemanticity |

## YouTube channels

**Mathematics and intuition**

| | Channel | About |
|:-:|---|---|
| <img src="assets/covers/yt-3blue1brown.svg" width="150" alt="3Blue1Brown"> | [3Blue1Brown](https://www.youtube.com/@3blue1brown) | Visual series on linear algebra, calculus and neural networks. |
| <img src="assets/covers/yt-statquest.svg" width="150" alt="StatQuest"> | [StatQuest](https://www.youtube.com/@statquest) | Statistics and ML methods explained one idea at a time. |
| <img src="assets/covers/yt-eigensteve.svg" width="150" alt="Steve Brunton"> | [Steve Brunton](https://www.youtube.com/@Eigensteve) | SVD, dynamical systems and data-driven science. |
| <img src="assets/covers/yt-ritvikmath.svg" width="150" alt="ritvikmath"> | [ritvikmath](https://www.youtube.com/@ritvikmath) | Data science math and time series. |
| <img src="assets/covers/yt-mutual_information.svg" width="150" alt="Mutual Information"> | [Mutual Information](https://www.youtube.com/@Mutual_Information) | Statistics and RL explained with careful visuals. |
| <img src="assets/covers/yt-serranoacademy.svg" width="150" alt="Serrano.Academy"> | [Serrano.Academy](https://www.youtube.com/@SerranoAcademy) | Accessible explanations of ML and LLM concepts. |

**Deep learning and LLMs**

| | Channel | About |
|:-:|---|---|
| <img src="assets/covers/yt-andrejkarpathy.svg" width="150" alt="Andrej Karpathy"> | [Andrej Karpathy](https://www.youtube.com/@AndrejKarpathy) | Code-along builds of neural networks and GPT. |
| <img src="assets/covers/yt-umarjamilai.svg" width="150" alt="Umar Jamil"> | [Umar Jamil](https://www.youtube.com/@umarjamilai) | Papers implemented from scratch: Transformer, LLaMA, diffusion. |
| <img src="assets/covers/yt-yannickilcher.svg" width="150" alt="Yannic Kilcher"> | [Yannic Kilcher](https://www.youtube.com/@YannicKilcher) | Detailed paper walkthroughs. |
| <img src="assets/covers/yt-aicoffeebreak.svg" width="150" alt="AI Coffee Break with Letitia"> | [AI Coffee Break with Letitia](https://www.youtube.com/@AICoffeeBreak) | Short explanations of recent papers. |
| <img src="assets/covers/yt-welchlabsvideo.svg" width="150" alt="Welch Labs"> | [Welch Labs](https://www.youtube.com/@WelchLabsVideo) | Long-form visual explanations of ML ideas. |
| <img src="assets/covers/yt-algorithmicsimplicity.svg" width="150" alt="Algorithmic Simplicity"> | [Algorithmic Simplicity](https://www.youtube.com/@algorithmicsimplicity) | Why particular architectures work. |
| <img src="assets/covers/yt-sebastianraschka.svg" width="150" alt="Sebastian Raschka"> | [Sebastian Raschka](https://www.youtube.com/@SebastianRaschka) | LLM internals and implementation. |
| <img src="assets/covers/yt-howardjeremyp.svg" width="150" alt="Jeremy Howard"> | [Jeremy Howard](https://www.youtube.com/@howardjeremyp) | fast.ai lectures and applied deep learning. |
| <img src="assets/covers/yt-codeemporium.svg" width="150" alt="CodeEmporium"> | [CodeEmporium](https://www.youtube.com/@CodeEmporium) | Transformers and ML concepts. |
| <img src="assets/covers/yt-twominutepapers.svg" width="150" alt="Two Minute Papers"> | [Two Minute Papers](https://www.youtube.com/@TwoMinutePapers) | Brief summaries of new research results. |

**University lectures**

| | Channel | About |
|:-:|---|---|
| <img src="assets/covers/yt-stanfordonline.svg" width="150" alt="Stanford Online"> | [Stanford Online](https://www.youtube.com/@stanfordonline) | Recorded CS229, CS224n, CS231n, CS336 and CS25. |
| <img src="assets/covers/yt-aamini.svg" width="150" alt="MIT 6.S191 (Alexander Amini)"> | [MIT 6.S191 (Alexander Amini)](https://www.youtube.com/@AAmini) | MIT introduction to deep learning. |
| <img src="assets/covers/yt-simonsinstitutetoc.svg" width="150" alt="Simons Institute"> | [Simons Institute](https://www.youtube.com/@SimonsInstituteTOC) | Workshops on the theory of learning. |
| <img src="assets/covers/yt-freecodecamp.svg" width="150" alt="freeCodeCamp"> | [freeCodeCamp](https://www.youtube.com/@freecodecamp) | Full-length programming and ML courses. |

**Data science and engineering**

| | Channel | About |
|:-:|---|---|
| <img src="assets/covers/yt-dataschool.svg" width="150" alt="Data School"> | [Data School](https://www.youtube.com/@dataschool) | pandas and scikit-learn practice. |
| <img src="assets/covers/yt-coreyms.svg" width="150" alt="Corey Schafer"> | [Corey Schafer](https://www.youtube.com/@coreyms) | Python and pandas fundamentals. |
| <img src="assets/covers/yt-sentdex.svg" width="150" alt="sentdex"> | [sentdex](https://www.youtube.com/@sentdex) | Python ML projects. |
| <img src="assets/covers/yt-krishnaik06.svg" width="150" alt="Krish Naik"> | [Krish Naik](https://www.youtube.com/@krishnaik06) | End-to-end data science and MLOps projects. |
| <img src="assets/covers/yt-huggingface.svg" width="150" alt="Hugging Face"> | [Hugging Face](https://www.youtube.com/@HuggingFace) | Tooling tutorials and community talks. |
| <img src="assets/covers/yt-deeplearningai.svg" width="150" alt="DeepLearning.AI"> | [DeepLearning.AI](https://www.youtube.com/@Deeplearningai) | Talks and course material. |

**Interviews**

| | Channel | About |
|:-:|---|---|
| <img src="assets/covers/yt-dwarkeshpatel.svg" width="150" alt="Dwarkesh Patel"> | [Dwarkesh Patel](https://www.youtube.com/@DwarkeshPatel) | Long interviews with researchers. |
| <img src="assets/covers/yt-machinelearningstreettalk.svg" width="150" alt="Machine Learning Street Talk"> | [Machine Learning Street Talk](https://www.youtube.com/@MachineLearningStreetTalk) | Technical discussions with researchers. |
| <img src="assets/covers/yt-lexfridman.svg" width="150" alt="Lex Fridman"> | [Lex Fridman](https://www.youtube.com/@lexfridman) | Long-form conversations about AI and science. |

## Websites, blogs and newsletters

**Explainers**

| | Resource | About |
|:-:|---|---|
| <img src="assets/covers/web-illustrated.svg" width="150" alt="The Illustrated Transformer"> | [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | Jay Alammar's diagram-by-diagram walk through attention. |
| <img src="assets/covers/web-annotated.svg" width="150" alt="The Annotated Transformer"> | [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/) | The original paper interleaved with working code. |
| <img src="assets/covers/web-colah.svg" width="150" alt="Understanding LSTM Networks"> | [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) | Chris Olah's explanation of gated recurrent networks. |
| <img src="assets/covers/web-karpathyrnn.svg" width="150" alt="The Unreasonable Effectiveness of RNNs"> | [The Unreasonable Effectiveness of RNNs](https://karpathy.github.io/2015/05/21/rnn-effectiveness/) | Character-level language models and what they learn. |
| <img src="assets/covers/web-recipe.svg" width="150" alt="A Recipe for Training Neural Networks"> | [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) | A debugging-first process for training models. |
| <img src="assets/covers/web-distill.svg" width="150" alt="Distill"> | [Distill](https://distill.pub/) | Archive of interactive research articles. |

**Blogs**

| | Resource | About |
|:-:|---|---|
| <img src="assets/covers/web-lilianweng.svg" width="150" alt="Lil&#x27;Log"> | [Lil'Log](https://lilianweng.github.io/) | Lilian Weng's long surveys on agents, diffusion, RL and more. |
| <img src="assets/covers/web-raschka.svg" width="150" alt="Ahead of AI"> | [Ahead of AI](https://magazine.sebastianraschka.com/) | Sebastian Raschka on LLM research. |
| <img src="assets/covers/web-chiphuyen.svg" width="150" alt="Chip Huyen"> | [Chip Huyen](https://huyenchip.com/) | ML systems and AI engineering. |
| <img src="assets/covers/web-eugeneyan.svg" width="150" alt="Eugene Yan"> | [Eugene Yan](https://eugeneyan.com/) | Applied ML, recommender systems and LLM patterns. |
| <img src="assets/covers/web-willison.svg" width="150" alt="Simon Willison"> | [Simon Willison](https://simonwillison.net/) | Hands-on notes on LLM tools. |
| <img src="assets/covers/web-interconnects.svg" width="150" alt="Interconnects"> | [Interconnects](https://www.interconnects.ai/) | Nathan Lambert on post-training and open models. |
| <img src="assets/covers/web-circuits.svg" width="150" alt="Transformer Circuits"> | [Transformer Circuits](https://transformer-circuits.pub/) | Interpretability research publications. |
| <img src="assets/covers/web-hfblog.svg" width="150" alt="Hugging Face Blog"> | [Hugging Face Blog](https://huggingface.co/blog) | Tutorials and model releases. |

**Newsletters**

| | Resource | About |
|:-:|---|---|
| <img src="assets/covers/web-thebatch.svg" width="150" alt="The Batch"> | [The Batch](https://www.deeplearning.ai/the-batch/) | Weekly news from DeepLearning.AI. |
| <img src="assets/covers/web-importai.svg" width="150" alt="Import AI"> | [Import AI](https://jack-clark.net/) | Weekly research digest by Jack Clark. |

**Research tools**

| | Resource | About |
|:-:|---|---|
| <img src="assets/covers/web-hfpapers.svg" width="150" alt="Hugging Face Papers"> | [Hugging Face Papers](https://huggingface.co/papers) | Daily papers with linked code and models. |
| <img src="assets/covers/web-alphaxiv.svg" width="150" alt="alphaXiv"> | [alphaXiv](https://www.alphaxiv.org/) | Discussion threads on arXiv papers. |
| <img src="assets/covers/web-connected.svg" width="150" alt="Connected Papers"> | [Connected Papers](https://www.connectedpapers.com/) | Citation graphs for finding related work. |
| <img src="assets/covers/web-semscholar.svg" width="150" alt="Semantic Scholar"> | [Semantic Scholar](https://www.semanticscholar.org/) | Paper search with citation context. |
| <img src="assets/covers/web-arxiv.svg" width="150" alt="arXiv: cs.LG, cs.CL, cs.CV"> | [arXiv: cs.LG, cs.CL, cs.CV](https://arxiv.org/list/cs.LG/recent) | New preprints in learning, language and vision. |

**Documentation**

| | Resource | About |
|:-:|---|---|
| <img src="assets/covers/web-skdocs.svg" width="150" alt="scikit-learn User Guide"> | [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) | Reads as a textbook on classical ML. |
| <img src="assets/covers/web-pttut.svg" width="150" alt="PyTorch Tutorials"> | [PyTorch Tutorials](https://pytorch.org/tutorials/) | Official tutorials from tensors to distributed training. |
| <img src="assets/covers/web-hfdocs.svg" width="150" alt="Transformers Documentation"> | [Transformers Documentation](https://huggingface.co/docs/transformers/index) | Models, tokenizers, training and inference. |
| <img src="assets/covers/web-polars.svg" width="150" alt="Polars User Guide"> | [Polars User Guide](https://docs.pola.rs/) | Fast DataFrames with a lazy query engine. |

## Practice

Datasets, competitions and exercises for applying what the sections above teach.

| | Resource | About |
|:-:|---|---|
| <img src="assets/covers/practice-kagglecomp.svg" width="150" alt="Kaggle"> | [Kaggle](https://www.kaggle.com/) | Competitions, datasets and public notebooks. |
| <img src="assets/covers/practice-hfdata.svg" width="150" alt="Hugging Face Datasets"> | [Hugging Face Datasets](https://huggingface.co/datasets) | Text, vision and audio datasets. |
| <img src="assets/covers/practice-uci.svg" width="150" alt="UCI ML Repository"> | [UCI ML Repository](https://archive.ics.uci.edu/) | Classic tabular datasets. |
| <img src="assets/covers/practice-sqlbolt.svg" width="150" alt="SQLBolt"> | [SQLBolt](https://sqlbolt.com/) | Interactive SQL lessons. |
| <img src="assets/covers/practice-stratascratch.svg" width="150" alt="StrataScratch"> | [StrataScratch](https://www.stratascratch.com/) | SQL and Python questions from data science interviews. |
| <img src="assets/covers/practice-deepml.svg" width="150" alt="Deep-ML"> | [Deep-ML](https://www.deep-ml.com/) | Coding problems on ML and linear algebra. |
| <img src="assets/covers/practice-aoc.svg" width="150" alt="Advent of Code"> | [Advent of Code](https://adventofcode.com/) | Yearly programming puzzles. |

## Contributing

Suggestions and corrections are welcome. Resources are stored in `tools/build.py`; see [CONTRIBUTING.md](CONTRIBUTING.md) for how to add one and regenerate this page.

## License

The selection, notes, diagrams and charts in this repository are released under [CC0 1.0](LICENSE). The linked books, papers, courses and videos belong to their authors.
