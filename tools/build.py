"""Build README.md and the resource images in assets/covers/.

All resources live in the lists below. To add one, append an entry and run:
    python tools/build.py
"""
from html import escape
from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parent.parent
COVERS = ROOT / "assets" / "covers"
COVERS.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------------------------------
# Visual identity of each area: (accent, tint, ink for the glyph)
# --------------------------------------------------------------------------
PALETTE = {
    "blue": ("#257de0", "#eaf2fc", "#1757ac"),
    "orange": ("#f47230", "#fdf0e8", "#b8501c"),
    "aqua": ("#00b894", "#e3f6f1", "#00806a"),
    "yellow": ("#f2a600", "#fdf4de", "#8f6000"),
    "magenta": ("#ee7fac", "#fcedf3", "#a8335f"),
    "green": ("#008a17", "#e4f2e6", "#006c10"),
    "violet": ("#6a4ce2", "#efebfc", "#4f35b8"),
    "red": ("#ec4647", "#fde9e9", "#b52a2b"),
}

AREAS = {
    # key: (title, colour, glyph)
    "tools": ("Programming and tools", "blue", "code"),
    "math": ("Mathematics", "violet", "matrix"),
    "stats": ("Probability and statistics", "aqua", "bell"),
    "ds": ("Data science practice", "orange", "bars"),
    "ml": ("Classical machine learning", "green", "tree"),
    "dl": ("Deep learning", "blue", "network"),
    "nlp": ("Language models and NLP", "magenta", "text"),
    "cv": ("Computer vision", "aqua", "eye"),
    "gen": ("Generative models", "violet", "noise"),
    "rl": ("Reinforcement learning", "red", "loop"),
    "graph": ("Graph learning", "yellow", "graph"),
    "apps": ("LLM applications: retrieval and agents", "magenta", "chain"),
    "mlops": ("MLOps and ML systems", "orange", "gear"),
    "video": ("YouTube channels", "red", "play"),
    "web": ("Websites, blogs and newsletters", "blue", "globe"),
    "practice": ("Practice", "green", "target"),
}

# --------------------------------------------------------------------------
# Books: (id, title, authors, url or "", area, level, access, note)
# --------------------------------------------------------------------------
BOOKS = [
    ("pdsh", "Python Data Science Handbook", "Jake VanderPlas", "https://jakevdp.github.io/PythonDataScienceHandbook/", "tools", "Introductory", "Free online", "NumPy, pandas, Matplotlib and scikit-learn, with every chapter as a runnable notebook."),
    ("pda", "Python for Data Analysis, 3rd ed.", "Wes McKinney", "https://wesmckinney.com/book/", "tools", "Introductory", "Free online", "pandas in depth, written by the library's original author."),
    ("thinkpy", "Think Python and Think Stats", "Allen Downey", "https://greenteapress.com/wp/", "tools", "Introductory", "Free online", "Short, code-first introductions to programming and to statistics."),

    ("mml", "Mathematics for Machine Learning", "Deisenroth, Faisal, Ong", "https://mml-book.github.io/", "math", "Introductory", "Free online", "Linear algebra, calculus, probability and optimization, limited to what ML uses."),
    ("strang", "Introduction to Linear Algebra", "Gilbert Strang", "https://math.mit.edu/~gs/linearalgebra/", "math", "Introductory", "Paid", "Companion to MIT 18.06; builds geometric intuition for matrices."),
    ("axler", "Linear Algebra Done Right, 4th ed.", "Sheldon Axler", "https://linear.axler.net/", "math", "Intermediate", "Free online", "Proof-based treatment centred on linear maps rather than determinants."),
    ("boyd", "Convex Optimization", "Boyd, Vandenberghe", "https://web.stanford.edu/~boyd/cvxbook/", "math", "Advanced", "Free online", "Standard reference for convex sets, duality and optimization algorithms."),
    ("cookbook", "The Matrix Cookbook", "Petersen, Pedersen", "https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf", "math", "Reference", "Free online", "Lookup table of matrix identities and derivatives."),
    ("mackay", "Information Theory, Inference, and Learning Algorithms", "David MacKay", "https://www.inference.org.uk/itila/book.html", "math", "Advanced", "Free online", "Connects entropy, coding and Bayesian inference to learning."),

    ("blitz", "Introduction to Probability, 2nd ed.", "Blitzstein, Hwang", "http://probabilitybook.net", "stats", "Introductory", "Free online", "The textbook behind Harvard Stat 110, with many worked problems."),
    ("rethinking", "Statistical Rethinking, 2nd ed.", "Richard McElreath", "https://xcelab.net/rm/", "stats", "Intermediate", "Paid", "Bayesian modelling taught through causal reasoning; lectures are free."),
    ("psds", "Practical Statistics for Data Scientists, 2nd ed.", "Bruce, Bruce, Gedeck", "", "stats", "Introductory", "Paid", "Statistics concepts as they are used in day-to-day data work."),
    ("wasserman", "All of Statistics", "Larry Wasserman", "", "stats", "Intermediate", "Paid", "A compact, rigorous survey of probability and inference."),
    ("bda", "Bayesian Data Analysis, 3rd ed.", "Gelman et al.", "http://www.stat.columbia.edu/~gelman/book/", "stats", "Advanced", "Free online", "Reference text for applied Bayesian modelling."),

    ("r4ds", "R for Data Science, 2nd ed.", "Wickham, Cetinkaya-Rundel, Grolemund", "https://r4ds.hadley.nz/", "ds", "Introductory", "Free online", "Import, tidy, transform, visualize, model; the workflow applies in any language."),
    ("wilke", "Fundamentals of Data Visualization", "Claus Wilke", "https://clauswilke.com/dataviz/", "ds", "Introductory", "Free online", "How to choose and design charts that represent data accurately."),
    ("swd", "Storytelling with Data", "Cole Nussbaumer Knaflic", "", "ds", "Introductory", "Paid", "Presenting analysis to non-technical audiences."),
    ("fpp3", "Forecasting: Principles and Practice, 3rd ed.", "Hyndman, Athanasopoulos", "https://otexts.com/fpp3/", "ds", "Intermediate", "Free online", "Time series decomposition, exponential smoothing, ARIMA and evaluation."),
    ("fes", "Feature Engineering and Selection", "Kuhn, Johnson", "https://bookdown.org/max/FES/", "ds", "Intermediate", "Free online", "Encoding, transforming and selecting predictors."),
    ("mixtape", "Causal Inference: The Mixtape", "Scott Cunningham", "https://mixtape.scunning.com/", "ds", "Intermediate", "Free online", "Potential outcomes, DAGs, difference-in-differences, regression discontinuity."),
    ("brave", "Causal Inference for the Brave and True", "Matheus Facure", "https://matheusfacure.github.io/python-causality-handbook/", "ds", "Intermediate", "Free online", "The same causal toolkit, implemented in Python."),
    ("kohavi", "Trustworthy Online Controlled Experiments", "Kohavi, Tang, Xu", "https://experimentguide.com/", "ds", "Intermediate", "Paid", "Designing and analysing A/B tests at scale."),
    ("mmds", "Mining of Massive Datasets", "Leskovec, Rajaraman, Ullman", "http://www.mmds.org/", "ds", "Intermediate", "Free online", "Hashing, streams, link analysis and recommendation at scale."),

    ("islp", "An Introduction to Statistical Learning (Python ed.)", "James, Witten, Hastie, Tibshirani, Taylor", "https://www.statlearning.com/", "ml", "Introductory", "Free online", "The standard first ML textbook: regression, classification, resampling, trees."),
    ("geron", "Hands-On Machine Learning, 3rd ed.", "Aurélien Géron", "https://github.com/ageron/handson-ml3", "ml", "Introductory", "Paid, code free", "Scikit-learn and Keras from end to end; the notebooks are public."),
    ("burkov", "The Hundred-Page Machine Learning Book", "Andriy Burkov", "https://themlbook.com/", "ml", "Introductory", "Paid", "A short overview, useful for review."),
    ("esl", "The Elements of Statistical Learning", "Hastie, Tibshirani, Friedman", "https://hastie.su.domains/ElemStatLearn/", "ml", "Advanced", "Free online", "The mathematical treatment behind ISL."),
    ("prml", "Pattern Recognition and Machine Learning", "Christopher Bishop", "https://www.microsoft.com/en-us/research/people/cmbishop/prml-book/", "ml", "Advanced", "Free online", "Probabilistic view of ML: graphical models, EM, variational inference."),
    ("murphy", "Probabilistic Machine Learning, Books 1 and 2", "Kevin Murphy", "https://probml.github.io/pml-book/", "ml", "Advanced", "Free online", "Broad and current reference covering classical and deep methods."),
    ("uml", "Understanding Machine Learning: From Theory to Algorithms", "Shalev-Shwartz, Ben-David", "https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/", "ml", "Advanced", "Free online", "PAC learning, VC dimension and generalization bounds."),
    ("mlstory", "Patterns, Predictions, and Actions", "Hardt, Recht", "https://mlstory.org/", "ml", "Intermediate", "Free online", "ML with attention to datasets, benchmarks and causal questions."),
    ("molnar", "Interpretable Machine Learning", "Christoph Molnar", "https://christophm.github.io/interpretable-ml-book/", "ml", "Intermediate", "Free online", "Feature importance, partial dependence, SHAP and LIME explained."),
    ("fairml", "Fairness and Machine Learning", "Barocas, Hardt, Narayanan", "https://fairmlbook.org/", "ml", "Intermediate", "Free online", "Formal definitions of fairness and their limits."),
    ("aima", "Artificial Intelligence: A Modern Approach, 4th ed.", "Russell, Norvig", "https://aima.cs.berkeley.edu/", "ml", "Intermediate", "Paid", "Search, logic, planning and probabilistic reasoning: AI beyond ML."),

    ("nielsen", "Neural Networks and Deep Learning", "Michael Nielsen", "http://neuralnetworksanddeeplearning.com/", "dl", "Introductory", "Free online", "Builds backpropagation from first principles with interactive figures."),
    ("udl", "Understanding Deep Learning", "Simon Prince", "https://udlbook.github.io/udlbook/", "dl", "Intermediate", "Free online", "Current, clearly illustrated textbook covering transformers and diffusion."),
    ("d2l", "Dive into Deep Learning", "Zhang, Lipton, Li, Smola", "https://d2l.ai/", "dl", "Intermediate", "Free online", "Each concept paired with runnable PyTorch, JAX or TensorFlow code."),
    ("chollet", "Deep Learning with Python, 3rd ed.", "Chollet, Watson", "https://deeplearningwithpython.io/", "dl", "Introductory", "Free online", "Practical deep learning with Keras, including GPT-style models and diffusion."),
    ("bishopdl", "Deep Learning: Foundations and Concepts", "Bishop, Bishop", "https://www.bishopbook.com/", "dl", "Advanced", "Paid", "Rigorous modern treatment from the author of PRML."),
    ("goodfellow", "Deep Learning", "Goodfellow, Bengio, Courville", "https://www.deeplearningbook.org/", "dl", "Advanced", "Free online", "The 2016 reference; the math and regularization chapters remain useful."),
    ("lbdl", "The Little Book of Deep Learning", "François Fleuret", "https://fleuret.org/francois/lbdl.html", "dl", "Intermediate", "Free online", "A dense 150-page summary of the field."),
    ("alice", "Alice's Adventures in a Differentiable Wonderland", "Simone Scardapane", "https://arxiv.org/abs/2404.17625", "dl", "Intermediate", "Free online", "Neural networks presented as compositions of differentiable functions."),
    ("pdlt", "The Principles of Deep Learning Theory", "Roberts, Yaida, Hanin", "https://arxiv.org/abs/2106.10165", "dl", "Advanced", "Free online", "Effective theory of wide networks at initialization and training."),
    ("edp", "The Elements of Differentiable Programming", "Blondel, Roulet", "https://arxiv.org/abs/2403.14606", "dl", "Advanced", "Free online", "Automatic differentiation and differentiable programs in depth."),

    ("slp", "Speech and Language Processing, 3rd ed. draft", "Jurafsky, Martin", "https://web.stanford.edu/~jurafsky/slp3/", "nlp", "Intermediate", "Free online", "The standard NLP textbook, updated for transformers and LLMs."),
    ("nlptrans", "Natural Language Processing with Transformers", "Tunstall, von Werra, Wolf", "https://github.com/nlp-with-transformers/notebooks", "nlp", "Intermediate", "Paid, code free", "Applied NLP with the Hugging Face ecosystem."),
    ("llmscratch", "Build a Large Language Model (From Scratch)", "Sebastian Raschka", "https://github.com/rasbt/LLMs-from-scratch", "nlp", "Intermediate", "Paid, code free", "Tokenizer, attention, pre-training and fine-tuning of a GPT-style model, step by step."),
    ("handsonllm", "Hands-On Large Language Models", "Alammar, Grootendorst", "https://github.com/HandsOnLLM/Hands-On-Large-Language-Models", "nlp", "Introductory", "Paid, code free", "Visual explanations of embeddings, attention and LLM use cases."),
    ("fllm", "Foundations of Large Language Models", "Xiao, Zhu", "https://arxiv.org/abs/2501.09223", "nlp", "Intermediate", "Free online", "Pre-training, generation, prompting and alignment."),
    ("rlhfbook", "Reinforcement Learning from Human Feedback", "Nathan Lambert", "https://rlhfbook.com/", "nlp", "Advanced", "Free online", "Reward models, PPO, DPO and the rest of post-training."),

    ("visionbook", "Foundations of Computer Vision", "Torralba, Isola, Freeman", "https://visionbook.mit.edu/", "cv", "Intermediate", "Free online", "Modern computer vision from image formation to deep models."),
    ("szeliski", "Computer Vision: Algorithms and Applications, 2nd ed.", "Richard Szeliski", "https://szeliski.org/Book/", "cv", "Intermediate", "Free online", "Geometry, features, stereo and recognition."),

    ("sutton", "Reinforcement Learning: An Introduction, 2nd ed.", "Sutton, Barto", "http://incompleteideas.net/book/the-book-2nd.html", "rl", "Intermediate", "Free online", "Bandits, MDPs, temporal-difference learning and policy gradients."),
    ("adm", "Algorithms for Decision Making", "Kochenderfer, Wheeler, Wray", "https://algorithmsbook.com/", "rl", "Advanced", "Free online", "Planning and decisions under uncertainty, with algorithms in Julia."),

    ("grl", "Graph Representation Learning", "William Hamilton", "https://www.cs.mcgill.ca/~wlh/grl_book/", "graph", "Intermediate", "Free online", "Node embeddings, graph neural networks and generative graph models."),
    ("gdl", "Geometric Deep Learning", "Bronstein, Bruna, Cohen, Veličković", "https://arxiv.org/abs/2104.13478", "graph", "Advanced", "Free online", "Symmetry and invariance as a common framework for CNNs, GNNs and transformers."),

    ("aieng", "AI Engineering", "Chip Huyen", "", "apps", "Intermediate", "Paid", "Building applications on foundation models: evaluation, RAG, agents, fine-tuning."),

    ("dmls", "Designing Machine Learning Systems", "Chip Huyen", "", "mlops", "Intermediate", "Paid", "Data, features, deployment and monitoring of production ML."),
    ("ddia", "Designing Data-Intensive Applications", "Martin Kleppmann", "https://dataintensive.net/", "mlops", "Intermediate", "Paid", "Storage, replication, partitioning and stream processing."),
    ("fde", "Fundamentals of Data Engineering", "Reis, Housley", "", "mlops", "Introductory", "Paid", "The data engineering lifecycle and its main architectures."),
    ("rulesml", "Rules of Machine Learning", "Martin Zinkevich", "https://developers.google.com/machine-learning/guides/rules-of-ml", "mlops", "Introductory", "Free online", "Practical guidance from production ML at Google."),
]

# --------------------------------------------------------------------------
# Courses: (id, title, provider, url, area, note)
# --------------------------------------------------------------------------
COURSES = [
    ("missing", "The Missing Semester of Your CS Education", "MIT", "https://missing.csail.mit.edu/", "tools", "Shell, Git, editors, debugging and other everyday tooling."),
    ("cs50ai", "CS50's Introduction to AI with Python", "Harvard", "https://cs50.harvard.edu/ai/", "tools", "Search, knowledge, uncertainty and learning, with Python projects."),
    ("mit1806", "18.06 Linear Algebra", "MIT OpenCourseWare", "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/", "math", "Gilbert Strang's lectures on the four fundamental subspaces."),
    ("mit18065", "18.065 Matrix Methods in Data Analysis and ML", "MIT OpenCourseWare", "https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/", "math", "SVD, low-rank approximation and optimization for ML."),
    ("stat110", "Stat 110: Probability", "Harvard", "https://stat110.hsites.harvard.edu/", "stats", "Lectures, handouts and problems by Joe Blitzstein."),
    ("rethinkcourse", "Statistical Rethinking lectures", "Richard McElreath", "https://github.com/rmcelreath/stat_rethinking_2024", "stats", "Full Bayesian course with recorded lectures and homework."),
    ("kaggle", "Kaggle Learn", "Kaggle", "https://www.kaggle.com/learn", "ds", "Short interactive lessons on pandas, SQL, visualization and ML."),
    ("dezoom", "Data Engineering Zoomcamp", "DataTalks.Club", "https://github.com/DataTalksClub/data-engineering-zoomcamp", "ds", "Docker, Terraform, warehousing, Spark and Kafka."),
    ("cs246", "CS246: Mining Massive Datasets", "Stanford", "https://web.stanford.edu/class/cs246/", "ds", "Algorithms for large-scale data analysis."),
    ("ngml", "Machine Learning Specialization", "DeepLearning.AI and Stanford", "https://www.coursera.org/specializations/machine-learning-introduction", "ml", "Andrew Ng's introduction to supervised and unsupervised learning."),
    ("mlcc", "Machine Learning Crash Course", "Google", "https://developers.google.com/machine-learning/crash-course", "ml", "Short, practical overview with interactive exercises."),
    ("cs229", "CS229: Machine Learning", "Stanford", "https://cs229.stanford.edu/", "ml", "Mathematical derivations of the main ML algorithms."),
    ("mlzoom", "Machine Learning Zoomcamp", "DataTalks.Club", "https://github.com/DataTalksClub/machine-learning-zoomcamp", "ml", "Project-based course that ends with deployed models."),
    ("zerotohero", "Neural Networks: Zero to Hero", "Andrej Karpathy", "https://karpathy.ai/zero-to-hero.html", "dl", "Builds autograd, language models and GPT from scratch in code."),
    ("fastai", "Practical Deep Learning for Coders", "fast.ai", "https://course.fast.ai/", "dl", "Top-down course: train useful models first, study internals after."),
    ("dlspec", "Deep Learning Specialization", "DeepLearning.AI", "https://www.coursera.org/specializations/deep-learning", "dl", "Structured coverage of networks, tuning, CNNs and sequence models."),
    ("mit6s191", "6.S191: Introduction to Deep Learning", "MIT", "http://introtodeeplearning.com/", "dl", "Compact lecture series, updated every year."),
    ("efficientml", "6.5940: TinyML and Efficient Deep Learning", "MIT", "https://efficientml.ai/", "dl", "Quantization, pruning, distillation and efficient LLM inference."),
    ("cs224n", "CS224n: NLP with Deep Learning", "Stanford", "https://web.stanford.edu/class/cs224n/", "nlp", "Word vectors to transformers and LLMs."),
    ("cs336", "CS336: Language Modeling from Scratch", "Stanford", "https://stanford-cs336.github.io/", "nlp", "Data, tokenization, architecture, training and alignment of an LLM."),
    ("cs25", "CS25: Transformers United", "Stanford", "https://web.stanford.edu/class/cs25/", "nlp", "Seminar talks by researchers working on transformers."),
    ("cs231n", "CS231n: Deep Learning for Computer Vision", "Stanford", "https://cs231n.stanford.edu/", "cv", "CNNs, detection, segmentation and vision transformers."),
    ("cs236", "CS236: Deep Generative Models", "Stanford", "https://deepgenerativemodels.github.io/", "gen", "Autoregressive models, VAEs, GANs, flows and diffusion."),
    ("silver", "Reinforcement Learning Course", "David Silver, UCL", "https://www.davidsilver.uk/teaching/", "rl", "MDPs, dynamic programming, TD learning and policy gradients."),
    ("cs285", "CS285: Deep Reinforcement Learning", "UC Berkeley", "https://rail.eecs.berkeley.edu/deeprlcourse/", "rl", "Policy gradients, actor-critic, model-based and offline RL."),
    ("cs234", "CS234: Reinforcement Learning", "Stanford", "https://web.stanford.edu/class/cs234/", "rl", "RL foundations through to RL for language models."),
    ("spinningup", "Spinning Up in Deep RL", "OpenAI", "https://spinningup.openai.com/", "rl", "Explanations and reference implementations of key algorithms."),
    ("cs224w", "CS224W: Machine Learning with Graphs", "Stanford", "https://web.stanford.edu/class/cs224w/", "graph", "Graph neural networks, knowledge graphs and recommendation."),
    ("hflearn", "Hugging Face Learn", "Hugging Face", "https://huggingface.co/learn", "apps", "Courses on LLMs, agents, diffusion, audio and deep RL."),
    ("llmagents", "LLM Agents MOOC", "UC Berkeley", "https://llmagents-learning.org/", "apps", "Reasoning, planning, tool use and agent evaluation."),
    ("dlaishort", "Short Courses", "DeepLearning.AI", "https://www.deeplearning.ai/short-courses/", "apps", "One-to-two-hour courses on RAG, agents, evaluation and fine-tuning."),
    ("anthropiccourses", "Anthropic Courses", "Anthropic", "https://github.com/anthropics/courses", "apps", "Prompt engineering and tool use, as notebooks."),
    ("llmzoom", "LLM Zoomcamp", "DataTalks.Club", "https://github.com/DataTalksClub/llm-zoomcamp", "apps", "Build and evaluate a RAG application."),
    ("madewithml", "Made With ML", "Goku Mohandas", "https://madewithml.com/", "mlops", "Design, develop, deploy and iterate on ML systems."),
    ("mlopszoom", "MLOps Zoomcamp", "DataTalks.Club", "https://github.com/DataTalksClub/mlops-zoomcamp", "mlops", "Experiment tracking, orchestration, deployment and monitoring."),
    ("fsdl", "Full Stack Deep Learning", "FSDL", "https://fullstackdeeplearning.com/", "mlops", "Taking deep learning projects into production."),
]

# --------------------------------------------------------------------------
# YouTube channels: (handle, name, group, note)
# --------------------------------------------------------------------------
CHANNELS = [
    ("3blue1brown", "3Blue1Brown", "Mathematics and intuition", "Visual series on linear algebra, calculus and neural networks."),
    ("statquest", "StatQuest", "Mathematics and intuition", "Statistics and ML methods explained one idea at a time."),
    ("Eigensteve", "Steve Brunton", "Mathematics and intuition", "SVD, dynamical systems and data-driven science."),
    ("ritvikmath", "ritvikmath", "Mathematics and intuition", "Data science math and time series."),
    ("Mutual_Information", "Mutual Information", "Mathematics and intuition", "Statistics and RL explained with careful visuals."),
    ("SerranoAcademy", "Serrano.Academy", "Mathematics and intuition", "Accessible explanations of ML and LLM concepts."),
    ("AndrejKarpathy", "Andrej Karpathy", "Deep learning and LLMs", "Code-along builds of neural networks and GPT."),
    ("umarjamilai", "Umar Jamil", "Deep learning and LLMs", "Papers implemented from scratch: Transformer, LLaMA, diffusion."),
    ("YannicKilcher", "Yannic Kilcher", "Deep learning and LLMs", "Detailed paper walkthroughs."),
    ("AICoffeeBreak", "AI Coffee Break with Letitia", "Deep learning and LLMs", "Short explanations of recent papers."),
    ("WelchLabsVideo", "Welch Labs", "Deep learning and LLMs", "Long-form visual explanations of ML ideas."),
    ("algorithmicsimplicity", "Algorithmic Simplicity", "Deep learning and LLMs", "Why particular architectures work."),
    ("SebastianRaschka", "Sebastian Raschka", "Deep learning and LLMs", "LLM internals and implementation."),
    ("howardjeremyp", "Jeremy Howard", "Deep learning and LLMs", "fast.ai lectures and applied deep learning."),
    ("CodeEmporium", "CodeEmporium", "Deep learning and LLMs", "Transformers and ML concepts."),
    ("TwoMinutePapers", "Two Minute Papers", "Deep learning and LLMs", "Brief summaries of new research results."),
    ("stanfordonline", "Stanford Online", "University lectures", "Recorded CS229, CS224n, CS231n, CS336 and CS25."),
    ("AAmini", "MIT 6.S191 (Alexander Amini)", "University lectures", "MIT introduction to deep learning."),
    ("SimonsInstituteTOC", "Simons Institute", "University lectures", "Workshops on the theory of learning."),
    ("freecodecamp", "freeCodeCamp", "University lectures", "Full-length programming and ML courses."),
    ("dataschool", "Data School", "Data science and engineering", "pandas and scikit-learn practice."),
    ("coreyms", "Corey Schafer", "Data science and engineering", "Python and pandas fundamentals."),
    ("sentdex", "sentdex", "Data science and engineering", "Python ML projects."),
    ("krishnaik06", "Krish Naik", "Data science and engineering", "End-to-end data science and MLOps projects."),
    ("HuggingFace", "Hugging Face", "Data science and engineering", "Tooling tutorials and community talks."),
    ("Deeplearningai", "DeepLearning.AI", "Data science and engineering", "Talks and course material."),
    ("DwarkeshPatel", "Dwarkesh Patel", "Interviews", "Long interviews with researchers."),
    ("MachineLearningStreetTalk", "Machine Learning Street Talk", "Interviews", "Technical discussions with researchers."),
    ("lexfridman", "Lex Fridman", "Interviews", "Long-form conversations about AI and science."),
]

# --------------------------------------------------------------------------
# Websites: (id, name, url, group, note)
# --------------------------------------------------------------------------
SITES = [
    ("illustrated", "The Illustrated Transformer", "https://jalammar.github.io/illustrated-transformer/", "Explainers", "Jay Alammar's diagram-by-diagram walk through attention."),
    ("annotated", "The Annotated Transformer", "https://nlp.seas.harvard.edu/annotated-transformer/", "Explainers", "The original paper interleaved with working code."),
    ("colah", "Understanding LSTM Networks", "https://colah.github.io/posts/2015-08-Understanding-LSTMs/", "Explainers", "Chris Olah's explanation of gated recurrent networks."),
    ("karpathyrnn", "The Unreasonable Effectiveness of RNNs", "https://karpathy.github.io/2015/05/21/rnn-effectiveness/", "Explainers", "Character-level language models and what they learn."),
    ("recipe", "A Recipe for Training Neural Networks", "https://karpathy.github.io/2019/04/25/recipe/", "Explainers", "A debugging-first process for training models."),
    ("distill", "Distill", "https://distill.pub/", "Explainers", "Archive of interactive research articles."),
    ("lilianweng", "Lil'Log", "https://lilianweng.github.io/", "Blogs", "Lilian Weng's long surveys on agents, diffusion, RL and more."),
    ("raschka", "Ahead of AI", "https://magazine.sebastianraschka.com/", "Blogs", "Sebastian Raschka on LLM research."),
    ("chiphuyen", "Chip Huyen", "https://huyenchip.com/", "Blogs", "ML systems and AI engineering."),
    ("eugeneyan", "Eugene Yan", "https://eugeneyan.com/", "Blogs", "Applied ML, recommender systems and LLM patterns."),
    ("willison", "Simon Willison", "https://simonwillison.net/", "Blogs", "Hands-on notes on LLM tools."),
    ("interconnects", "Interconnects", "https://www.interconnects.ai/", "Blogs", "Nathan Lambert on post-training and open models."),
    ("circuits", "Transformer Circuits", "https://transformer-circuits.pub/", "Blogs", "Interpretability research publications."),
    ("hfblog", "Hugging Face Blog", "https://huggingface.co/blog", "Blogs", "Tutorials and model releases."),
    ("thebatch", "The Batch", "https://www.deeplearning.ai/the-batch/", "Newsletters", "Weekly news from DeepLearning.AI."),
    ("importai", "Import AI", "https://jack-clark.net/", "Newsletters", "Weekly research digest by Jack Clark."),
    ("hfpapers", "Hugging Face Papers", "https://huggingface.co/papers", "Research tools", "Daily papers with linked code and models."),
    ("alphaxiv", "alphaXiv", "https://www.alphaxiv.org/", "Research tools", "Discussion threads on arXiv papers."),
    ("connected", "Connected Papers", "https://www.connectedpapers.com/", "Research tools", "Citation graphs for finding related work."),
    ("semscholar", "Semantic Scholar", "https://www.semanticscholar.org/", "Research tools", "Paper search with citation context."),
    ("arxiv", "arXiv: cs.LG, cs.CL, cs.CV", "https://arxiv.org/list/cs.LG/recent", "Research tools", "New preprints in learning, language and vision."),
    ("skdocs", "scikit-learn User Guide", "https://scikit-learn.org/stable/user_guide.html", "Documentation", "Reads as a textbook on classical ML."),
    ("pttut", "PyTorch Tutorials", "https://pytorch.org/tutorials/", "Documentation", "Official tutorials from tensors to distributed training."),
    ("hfdocs", "Transformers Documentation", "https://huggingface.co/docs/transformers/index", "Documentation", "Models, tokenizers, training and inference."),
    ("polars", "Polars User Guide", "https://docs.pola.rs/", "Documentation", "Fast DataFrames with a lazy query engine."),
]

PRACTICE = [
    ("kagglecomp", "Kaggle", "https://www.kaggle.com/", "Competitions, datasets and public notebooks."),
    ("hfdata", "Hugging Face Datasets", "https://huggingface.co/datasets", "Text, vision and audio datasets."),
    ("uci", "UCI ML Repository", "https://archive.ics.uci.edu/", "Classic tabular datasets."),
    ("sqlbolt", "SQLBolt", "https://sqlbolt.com/", "Interactive SQL lessons."),
    ("stratascratch", "StrataScratch", "https://www.stratascratch.com/", "SQL and Python questions from data science interviews."),
    ("deepml", "Deep-ML", "https://www.deep-ml.com/", "Coding problems on ML and linear algebra."),
    ("aoc", "Advent of Code", "https://adventofcode.com/", "Yearly programming puzzles."),
]

# --------------------------------------------------------------------------
# Papers: (year, title, authors, url, note)
# --------------------------------------------------------------------------
ERAS = [
    ("Foundations, 1948 to 2011", [
        (1948, "A Mathematical Theory of Communication", "Shannon", "https://doi.org/10.1002/j.1538-7305.1948.tb01338.x", "Defines entropy, the basis of cross-entropy loss."),
        (1950, "Computing Machinery and Intelligence", "Turing", "https://doi.org/10.1093/mind/LIX.236.433", "Frames the question of machine intelligence."),
        (1958, "The Perceptron", "Rosenblatt", "https://doi.org/10.1037/h0042519", "First trainable artificial neuron."),
        (1986, "Learning Representations by Back-Propagating Errors", "Rumelhart, Hinton, Williams", "https://doi.org/10.1038/323533a0", "Backpropagation for multi-layer networks."),
        (1989, "Approximation by Superpositions of a Sigmoidal Function", "Cybenko", "https://doi.org/10.1007/BF02551274", "Universal approximation theorem."),
        (1995, "Support-Vector Networks", "Cortes, Vapnik", "https://doi.org/10.1007/BF00994018", "Support vector machines."),
        (1997, "Long Short-Term Memory", "Hochreiter, Schmidhuber", "https://www.bioinf.jku.at/publications/older/2604.pdf", "Gated recurrence that preserves gradients over long sequences."),
        (1998, "Gradient-Based Learning Applied to Document Recognition", "LeCun et al.", "http://yann.lecun.com/exdb/publis/pdf/lecun-01a.pdf", "Convolutional networks (LeNet)."),
        (2001, "Random Forests", "Breiman", "https://doi.org/10.1023/A:1010933404324", "Bagged decision trees with random feature subsets."),
        (2001, "Statistical Modeling: The Two Cultures", "Breiman", "https://doi.org/10.1214/ss/1009213726", "Contrasts inference-driven and prediction-driven modelling."),
        (2003, "A Neural Probabilistic Language Model", "Bengio et al.", "https://www.jmlr.org/papers/v3/bengio03a.html", "Learned word embeddings inside a neural language model."),
        (2008, "Visualizing Data using t-SNE", "van der Maaten, Hinton", "https://www.jmlr.org/papers/v9/vandermaaten08a.html", "Nonlinear embedding for visualization."),
        (2010, "Understanding the Difficulty of Training Deep Feedforward Neural Networks", "Glorot, Bengio", "https://proceedings.mlr.press/v9/glorot10a.html", "Weight initialization and signal propagation."),
    ]),
    ("Deep learning takes over, 2012 to 2016", [
        (2012, "ImageNet Classification with Deep Convolutional Neural Networks", "Krizhevsky, Sutskever, Hinton", "https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html", "AlexNet: GPU-trained CNN that won ImageNet by a wide margin."),
        (2012, "A Few Useful Things to Know about Machine Learning", "Domingos", "https://doi.org/10.1145/2347736.2347755", "Practical lessons on generalization and features."),
        (2013, "Efficient Estimation of Word Representations in Vector Space", "Mikolov et al.", "https://arxiv.org/abs/1301.3781", "word2vec."),
        (2013, "Auto-Encoding Variational Bayes", "Kingma, Welling", "https://arxiv.org/abs/1312.6114", "Variational autoencoders and the reparameterization trick."),
        (2013, "Playing Atari with Deep Reinforcement Learning", "Mnih et al.", "https://arxiv.org/abs/1312.5602", "Deep Q-networks from pixels."),
        (2014, "GloVe: Global Vectors for Word Representation", "Pennington, Socher, Manning", "https://nlp.stanford.edu/pubs/glove.pdf", "Word vectors from co-occurrence statistics."),
        (2014, "Generative Adversarial Networks", "Goodfellow et al.", "https://arxiv.org/abs/1406.2661", "Generator and discriminator trained against each other."),
        (2014, "Dropout", "Srivastava et al.", "https://jmlr.org/papers/v15/srivastava14a.html", "Randomly dropping units as regularization."),
        (2014, "Adam: A Method for Stochastic Optimization", "Kingma, Ba", "https://arxiv.org/abs/1412.6980", "Adaptive moment estimation; the common default optimizer."),
        (2014, "Sequence to Sequence Learning with Neural Networks", "Sutskever, Vinyals, Le", "https://arxiv.org/abs/1409.3215", "Encoder-decoder for translation."),
        (2014, "Neural Machine Translation by Jointly Learning to Align and Translate", "Bahdanau, Cho, Bengio", "https://arxiv.org/abs/1409.0473", "Introduces the attention mechanism."),
        (2014, "Very Deep Convolutional Networks for Large-Scale Image Recognition", "Simonyan, Zisserman", "https://arxiv.org/abs/1409.1556", "VGG: depth with small filters."),
        (2014, "Going Deeper with Convolutions", "Szegedy et al.", "https://arxiv.org/abs/1409.4842", "Inception modules."),
        (2015, "Batch Normalization", "Ioffe, Szegedy", "https://arxiv.org/abs/1502.03167", "Normalizing activations to stabilize training."),
        (2015, "Distilling the Knowledge in a Neural Network", "Hinton, Vinyals, Dean", "https://arxiv.org/abs/1503.02531", "Training small models on a large model's outputs."),
        (2015, "U-Net", "Ronneberger, Fischer, Brox", "https://arxiv.org/abs/1505.04597", "Encoder-decoder with skips for segmentation; later used in diffusion."),
        (2015, "Faster R-CNN", "Ren et al.", "https://arxiv.org/abs/1506.01497", "Region proposal networks for detection."),
        (2015, "You Only Look Once", "Redmon et al.", "https://arxiv.org/abs/1506.02640", "Single-pass real-time detection."),
        (2015, "Human-Level Control through Deep Reinforcement Learning", "Mnih et al.", "https://doi.org/10.1038/nature14236", "DQN results across 49 Atari games."),
        (2015, "Deep Learning", "LeCun, Bengio, Hinton", "https://doi.org/10.1038/nature14539", "Review of the field in Nature."),
        (2015, "Hidden Technical Debt in Machine Learning Systems", "Sculley et al.", "https://proceedings.neurips.cc/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf", "Maintenance costs specific to ML in production."),
        (2015, "Deep Residual Learning for Image Recognition", "He et al.", "https://arxiv.org/abs/1512.03385", "Residual connections, now used in most deep architectures."),
        (2016, "Mastering the Game of Go with Deep Neural Networks and Tree Search", "Silver et al.", "https://doi.org/10.1038/nature16961", "AlphaGo: learned policy and value networks with search."),
        (2016, "XGBoost: A Scalable Tree Boosting System", "Chen, Guestrin", "https://arxiv.org/abs/1603.02754", "Gradient boosting widely used on tabular data."),
        (2016, "Why Should I Trust You?", "Ribeiro, Singh, Guestrin", "https://arxiv.org/abs/1602.04938", "LIME: local explanations of predictions."),
        (2016, "Layer Normalization", "Ba, Kiros, Hinton", "https://arxiv.org/abs/1607.06450", "Per-example normalization used in transformers."),
        (2016, "Semi-Supervised Classification with Graph Convolutional Networks", "Kipf, Welling", "https://arxiv.org/abs/1609.02907", "Graph convolutional networks."),
        (2016, "Understanding Deep Learning Requires Rethinking Generalization", "Zhang et al.", "https://arxiv.org/abs/1611.03530", "Networks can fit random labels, which challenges classical theory."),
    ]),
    ("Transformers, 2017 to 2019", [
        (2017, "Outrageously Large Neural Networks", "Shazeer et al.", "https://arxiv.org/abs/1701.06538", "Sparsely gated mixture of experts."),
        (2017, "Attention Is All You Need", "Vaswani et al.", "https://arxiv.org/abs/1706.03762", "The transformer architecture."),
        (2017, "Deep Reinforcement Learning from Human Preferences", "Christiano et al.", "https://arxiv.org/abs/1706.03741", "Learning a reward model from human comparisons."),
        (2017, "Proximal Policy Optimization Algorithms", "Schulman et al.", "https://arxiv.org/abs/1707.06347", "Stable policy gradient method, later used for RLHF."),
        (2017, "A Unified Approach to Interpreting Model Predictions", "Lundberg, Lee", "https://arxiv.org/abs/1705.07874", "SHAP values."),
        (2017, "Mask R-CNN", "He et al.", "https://arxiv.org/abs/1703.06870", "Instance segmentation."),
        (2017, "Graph Attention Networks", "Veličković et al.", "https://arxiv.org/abs/1710.10903", "Attention over graph neighbourhoods."),
        (2017, "Mastering Chess and Shogi by Self-Play", "Silver et al.", "https://arxiv.org/abs/1712.01815", "AlphaZero."),
        (2018, "Deep Contextualized Word Representations", "Peters et al.", "https://arxiv.org/abs/1802.05365", "ELMo: context-dependent embeddings."),
        (2018, "UMAP", "McInnes, Healy, Melville", "https://arxiv.org/abs/1802.03426", "Fast manifold-based dimensionality reduction."),
        (2018, "The Lottery Ticket Hypothesis", "Frankle, Carbin", "https://arxiv.org/abs/1803.03635", "Sparse subnetworks that train well from initialization."),
        (2018, "Datasheets for Datasets", "Gebru et al.", "https://arxiv.org/abs/1803.09010", "Standard documentation for datasets."),
        (2018, "Model Cards for Model Reporting", "Mitchell et al.", "https://arxiv.org/abs/1810.03993", "Standard documentation for models."),
        (2018, "Improving Language Understanding by Generative Pre-Training", "Radford et al.", "https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf", "GPT-1: pre-train a decoder, then fine-tune."),
        (2018, "Neural Tangent Kernel", "Jacot, Gabriel, Hongler", "https://arxiv.org/abs/1806.07572", "Infinite-width networks behave like kernel methods."),
        (2018, "BERT", "Devlin et al.", "https://arxiv.org/abs/1810.04805", "Masked-language-model pre-training of encoders."),
        (2018, "A Style-Based Generator Architecture for GANs", "Karras, Laine, Aila", "https://arxiv.org/abs/1812.04948", "StyleGAN."),
        (2019, "Language Models are Unsupervised Multitask Learners", "Radford et al.", "https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf", "GPT-2: zero-shot task performance from scale."),
        (2019, "The Bitter Lesson (essay)", "Sutton", "http://www.incompleteideas.net/IncIdeas/BitterLesson.html", "Argues that general methods using more compute win over time."),
        (2019, "RoBERTa", "Liu et al.", "https://arxiv.org/abs/1907.11692", "Shows how much training choices affect BERT."),
        (2019, "Sentence-BERT", "Reimers, Gurevych", "https://arxiv.org/abs/1908.10084", "Sentence embeddings for semantic search."),
        (2019, "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer", "Raffel et al.", "https://arxiv.org/abs/1910.10683", "T5."),
        (2019, "Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model", "Schrittwieser et al.", "https://arxiv.org/abs/1911.08265", "MuZero."),
        (2019, "Deep Double Descent", "Nakkiran et al.", "https://arxiv.org/abs/1912.02292", "Test error can fall again past the interpolation point."),
    ]),
    ("Scale and foundation models, 2020 to 2022", [
        (2020, "Scaling Laws for Neural Language Models", "Kaplan et al.", "https://arxiv.org/abs/2001.08361", "Loss follows power laws in parameters, data and compute."),
        (2020, "A Simple Framework for Contrastive Learning of Visual Representations", "Chen et al.", "https://arxiv.org/abs/2002.05709", "SimCLR."),
        (2020, "NeRF", "Mildenhall et al.", "https://arxiv.org/abs/2003.08934", "Neural radiance fields for 3D scenes."),
        (2020, "Dense Passage Retrieval for Open-Domain Question Answering", "Karpukhin et al.", "https://arxiv.org/abs/2004.04906", "Learned dense retrieval."),
        (2020, "ColBERT", "Khattab, Zaharia", "https://arxiv.org/abs/2004.12832", "Late-interaction retrieval."),
        (2020, "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", "Lewis et al.", "https://arxiv.org/abs/2005.11401", "Combines a retriever with a generator."),
        (2020, "Language Models are Few-Shot Learners", "Brown et al.", "https://arxiv.org/abs/2005.14165", "GPT-3 and in-context learning."),
        (2020, "Denoising Diffusion Probabilistic Models", "Ho, Jain, Abbeel", "https://arxiv.org/abs/2006.11239", "Practical diffusion models for images."),
        (2020, "wav2vec 2.0", "Baevski et al.", "https://arxiv.org/abs/2006.11477", "Self-supervised speech representations."),
        (2020, "Learning to Summarize from Human Feedback", "Stiennon et al.", "https://arxiv.org/abs/2009.01325", "RLHF applied to language generation."),
        (2020, "An Image is Worth 16x16 Words", "Dosovitskiy et al.", "https://arxiv.org/abs/2010.11929", "Vision Transformer (ViT)."),
        (2020, "Score-Based Generative Modeling through Stochastic Differential Equations", "Song et al.", "https://arxiv.org/abs/2011.13456", "Continuous-time view of diffusion."),
        (2021, "Switch Transformers", "Fedus, Zoph, Shazeer", "https://arxiv.org/abs/2101.03961", "Simplified mixture-of-experts at large scale."),
        (2021, "Learning Transferable Visual Models from Natural Language Supervision", "Radford et al.", "https://arxiv.org/abs/2103.00020", "CLIP: joint image and text embeddings."),
        (2021, "RoFormer", "Su et al.", "https://arxiv.org/abs/2104.09864", "Rotary position embeddings (RoPE)."),
        (2021, "LoRA: Low-Rank Adaptation of Large Language Models", "Hu et al.", "https://arxiv.org/abs/2106.09685", "Fine-tuning through small low-rank updates."),
        (2021, "Decision Transformer", "Chen et al.", "https://arxiv.org/abs/2106.01345", "Reinforcement learning as sequence modelling."),
        (2021, "Highly Accurate Protein Structure Prediction with AlphaFold", "Jumper et al.", "https://doi.org/10.1038/s41586-021-03819-2", "Protein structure prediction."),
        (2021, "Masked Autoencoders Are Scalable Vision Learners", "He et al.", "https://arxiv.org/abs/2111.06377", "Masked image modelling."),
        (2021, "A Mathematical Framework for Transformer Circuits", "Elhage et al.", "https://transformer-circuits.pub/2021/framework/index.html", "Reverse-engineering attention-only transformers."),
        (2021, "High-Resolution Image Synthesis with Latent Diffusion Models", "Rombach et al.", "https://arxiv.org/abs/2112.10752", "Diffusion in a compressed latent space (Stable Diffusion)."),
        (2022, "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models", "Wei et al.", "https://arxiv.org/abs/2201.11903", "Intermediate reasoning steps improve answers."),
        (2022, "Grokking", "Power et al.", "https://arxiv.org/abs/2201.02177", "Generalization long after the training set is fit."),
        (2022, "Training Language Models to Follow Instructions with Human Feedback", "Ouyang et al.", "https://arxiv.org/abs/2203.02155", "InstructGPT: SFT plus RLHF."),
        (2022, "Training Compute-Optimal Large Language Models", "Hoffmann et al.", "https://arxiv.org/abs/2203.15556", "Chinchilla: scale data together with parameters."),
        (2022, "Self-Consistency Improves Chain of Thought Reasoning", "Wang et al.", "https://arxiv.org/abs/2203.11171", "Sample several reasoning paths and vote."),
        (2022, "PaLM", "Chowdhery et al.", "https://arxiv.org/abs/2204.02311", "Scaling a dense model to 540B parameters."),
        (2022, "Flamingo", "Alayrac et al.", "https://arxiv.org/abs/2204.14198", "Few-shot vision-language model."),
        (2022, "FlashAttention", "Dao et al.", "https://arxiv.org/abs/2205.14135", "Exact attention with far less memory traffic."),
        (2022, "Emergent Abilities of Large Language Models", "Wei et al.", "https://arxiv.org/abs/2206.07682", "Abilities that appear only beyond some scale."),
        (2022, "Classifier-Free Diffusion Guidance", "Ho, Salimans", "https://arxiv.org/abs/2207.12598", "Trading diversity for fidelity in conditional diffusion."),
        (2022, "Why Do Tree-Based Models Still Outperform Deep Learning on Tabular Data?", "Grinsztajn, Oyallon, Varoquaux", "https://arxiv.org/abs/2207.08815", "Benchmark and explanation for tabular data."),
        (2022, "Toy Models of Superposition", "Elhage et al.", "https://transformer-circuits.pub/2022/toy_model/index.html", "How networks store more features than dimensions."),
        (2022, "ReAct: Synergizing Reasoning and Acting in Language Models", "Yao et al.", "https://arxiv.org/abs/2210.03629", "Interleaving reasoning with tool calls."),
        (2022, "Fast Inference from Transformers via Speculative Decoding", "Leviathan, Kalman, Matias", "https://arxiv.org/abs/2211.17192", "A small model drafts, the large model verifies."),
        (2022, "Constitutional AI", "Bai et al.", "https://arxiv.org/abs/2212.08073", "Alignment using AI feedback guided by written principles."),
        (2022, "Robust Speech Recognition via Large-Scale Weak Supervision", "Radford et al.", "https://arxiv.org/abs/2212.04356", "Whisper."),
        (2022, "Scalable Diffusion Models with Transformers", "Peebles, Xie", "https://arxiv.org/abs/2212.09748", "Diffusion Transformer (DiT)."),
    ]),
    ("Language models, reasoning and agents, 2023 to 2025", [
        (2023, "LLaMA", "Touvron et al.", "https://arxiv.org/abs/2302.13971", "Openly released foundation models."),
        (2023, "Toolformer", "Schick et al.", "https://arxiv.org/abs/2302.04761", "Language models that learn when to call tools."),
        (2023, "Reflexion", "Shinn et al.", "https://arxiv.org/abs/2303.11366", "Agents that improve through verbal self-feedback."),
        (2023, "Segment Anything", "Kirillov et al.", "https://arxiv.org/abs/2304.02643", "Promptable segmentation model."),
        (2023, "Generative Agents", "Park et al.", "https://arxiv.org/abs/2304.03442", "Agents with memory and planning in a simulated town."),
        (2023, "Visual Instruction Tuning", "Liu et al.", "https://arxiv.org/abs/2304.08485", "LLaVA."),
        (2023, "Tree of Thoughts", "Yao et al.", "https://arxiv.org/abs/2305.10601", "Search over intermediate reasoning steps."),
        (2023, "GQA: Training Generalized Multi-Query Transformer Models", "Ainslie et al.", "https://arxiv.org/abs/2305.13245", "Grouped-query attention for faster inference."),
        (2023, "QLoRA", "Dettmers et al.", "https://arxiv.org/abs/2305.14314", "Fine-tuning quantized models with LoRA."),
        (2023, "Voyager", "Wang et al.", "https://arxiv.org/abs/2305.16291", "An agent that builds a skill library in Minecraft."),
        (2023, "Direct Preference Optimization", "Rafailov et al.", "https://arxiv.org/abs/2305.18290", "Preference tuning without a separate reward model or RL loop."),
        (2023, "Llama 2", "Touvron et al.", "https://arxiv.org/abs/2307.09288", "Open chat models and their safety tuning."),
        (2023, "Lost in the Middle", "Liu et al.", "https://arxiv.org/abs/2307.03172", "Models use information at the ends of long contexts best."),
        (2023, "Efficient Memory Management for LLM Serving with PagedAttention", "Kwon et al.", "https://arxiv.org/abs/2309.06180", "vLLM."),
        (2023, "Mistral 7B", "Jiang et al.", "https://arxiv.org/abs/2310.06825", "Small model with sliding-window attention."),
        (2023, "SWE-bench", "Jimenez et al.", "https://arxiv.org/abs/2310.06770", "Evaluating models on real GitHub issues."),
        (2023, "Mamba: Linear-Time Sequence Modeling with Selective State Spaces", "Gu, Dao", "https://arxiv.org/abs/2312.00752", "State-space alternative to attention."),
        (2024, "Mixtral of Experts", "Jiang et al.", "https://arxiv.org/abs/2401.04088", "Open sparse mixture-of-experts model."),
        (2024, "From Local to Global: A Graph RAG Approach", "Edge et al.", "https://arxiv.org/abs/2404.16130", "Retrieval over an LLM-built knowledge graph."),
        (2024, "Scaling Monosemanticity", "Templeton et al.", "https://transformer-circuits.pub/2024/scaling-monosemanticity/", "Interpretable features extracted from a production model."),
        (2024, "The Llama 3 Herd of Models", "Llama Team", "https://arxiv.org/abs/2407.21783", "Detailed account of a modern training pipeline."),
        (2024, "DeepSeek-V3 Technical Report", "DeepSeek-AI", "https://arxiv.org/abs/2412.19437", "Efficient large-scale MoE training."),
        (2025, "DeepSeek-R1", "DeepSeek-AI", "https://arxiv.org/abs/2501.12948", "Reasoning learned through reinforcement learning."),
    ]),
]

# --------------------------------------------------------------------------
# Glyphs (32 x 32, stroked)
# --------------------------------------------------------------------------
GLYPHS = {
    "code": '<path d="M11 8 L3 16 L11 24 M21 8 L29 16 L21 24 M18 6 L14 26"/>',
    "matrix": '<path d="M8 4 H4 V28 H8 M24 4 H28 V28 H24"/><circle cx="11" cy="10" r="1.6"/><circle cx="16" cy="10" r="1.6"/><circle cx="21" cy="10" r="1.6"/><circle cx="11" cy="16" r="1.6"/><circle cx="16" cy="16" r="1.6"/><circle cx="21" cy="16" r="1.6"/><circle cx="11" cy="22" r="1.6"/><circle cx="16" cy="22" r="1.6"/><circle cx="21" cy="22" r="1.6"/>',
    "bell": '<path d="M2 26 H30 M3 25 C10 25 11 6 16 6 C21 6 22 25 29 25 M16 6 V26"/>',
    "bars": '<path d="M3 28 H29"/><rect x="5" y="17" width="5" height="11"/><rect x="13.5" y="8" width="5" height="20"/><rect x="22" y="13" width="5" height="15"/>',
    "tree": '<circle cx="16" cy="5" r="3"/><circle cx="8" cy="16" r="3"/><circle cx="24" cy="16" r="3"/><circle cx="4" cy="27" r="2.5"/><circle cx="12" cy="27" r="2.5"/><path d="M14 7.5 L9.5 13.5 M18 7.5 L22.5 13.5 M7 19 L5 24.5 M9 19 L11 24.5"/>',
    "network": '<circle cx="5" cy="8" r="2.5"/><circle cx="5" cy="24" r="2.5"/><circle cx="16" cy="5" r="2.5"/><circle cx="16" cy="16" r="2.5"/><circle cx="16" cy="27" r="2.5"/><circle cx="27" cy="16" r="2.5"/><path d="M7 9 L14 6 M7 9 L14 15 M7 9 L14 26 M7 23 L14 6 M7 23 L14 17 M7 23 L14 26 M18 6 L25 15 M18 16 L24.5 16 M18 26 L25 17"/>',
    "text": '<path d="M4 7 H28 M4 13 H24 M4 19 H28 M4 25 H18"/>',
    "eye": '<path d="M2 16 C8 6 24 6 30 16 C24 26 8 26 2 16 Z"/><circle cx="16" cy="16" r="5"/>',
    "noise": '<circle cx="6" cy="6" r="1.5"/><circle cx="14" cy="9" r="1.5"/><circle cx="24" cy="5" r="1.5"/><circle cx="9" cy="16" r="1.5"/><circle cx="20" cy="15" r="1.5"/><circle cx="28" cy="13" r="1.5"/><circle cx="5" cy="25" r="1.5"/><circle cx="15" cy="23" r="1.5"/><circle cx="25" cy="26" r="1.5"/><path d="M3 30 C10 18 20 30 29 20"/>',
    "loop": '<path d="M26 12 A11 11 0 1 0 27 20"/><path d="M27 5 V12 H20"/>',
    "graph": '<circle cx="6" cy="8" r="3"/><circle cx="25" cy="6" r="3"/><circle cx="16" cy="17" r="3"/><circle cx="6" cy="26" r="3"/><circle cx="27" cy="25" r="3"/><path d="M8.5 10 L13.5 15 M22.5 7.5 L18.3 15 M8.5 24 L13.5 19 M18.8 18.5 L24.5 23.5 M9 8 L22 6.3"/>',
    "chain": '<rect x="2" y="11" width="11" height="10" rx="2"/><rect x="19" y="11" width="11" height="10" rx="2"/><path d="M13 16 H19 M24.5 11 V5 H7.5 V11"/>',
    "gear": '<circle cx="16" cy="16" r="6"/><path d="M16 2 V7 M16 25 V30 M2 16 H7 M25 16 H30 M6 6 L9.5 9.5 M22.5 22.5 L26 26 M26 6 L22.5 9.5 M9.5 22.5 L6 26"/>',
    "play": '<rect x="2" y="6" width="28" height="20" rx="5"/><path d="M13 11 L21 16 L13 21 Z"/>',
    "globe": '<circle cx="16" cy="16" r="13"/><path d="M3 16 H29 M16 3 C9 9 9 23 16 29 M16 3 C23 9 23 23 16 29"/>',
    "target": '<circle cx="16" cy="16" r="13"/><circle cx="16" cy="16" r="8"/><circle cx="16" cy="16" r="3"/>',
}

FONT = "Helvetica, Arial, 'Segoe UI', sans-serif"


try:
    from PIL import ImageFont
    _FONTS = {}

    def text_width(text, size, bold):
        key = (size, bold)
        if key not in _FONTS:
            name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
            _FONTS[key] = ImageFont.truetype(name, size)
        # DejaVu is wider than Helvetica/Arial, so this errs on the safe side
        return _FONTS[key].getlength(text)
except Exception:  # Pillow or DejaVu fonts missing: estimate
    def text_width(text, size, bold):
        return len(text) * size * (0.62 if bold else 0.55)


def wrap(text, max_px, max_lines, size, bold=False):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_width(trial, size, bold) <= max_px or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(" ,.") + "…"
    out = []
    for l in lines:  # hard-truncate any single word that is still too long
        while text_width(l, size, bold) > max_px and len(l) > 2:
            l = l[:-2] + "…"
        out.append(l)
    return out


def tspans(lines, x, lh):
    return "".join(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{escape(l)}</tspan>'
                   for i, l in enumerate(lines))


def book_tile(path, title, authors, area):
    _, colour, glyph = AREAS[area]
    accent, tint, ink = PALETTE[colour]
    W, H = 120, 170
    tl = wrap(title, 100, 6, 11, True)
    al = wrap(authors, 92, 2, 8.5)
    ay = H - 12 - (len(al) - 1) * 11
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}">
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="6"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{tint}"/><rect width="9" height="{H}" fill="{accent}"/></g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="6" fill="none" stroke="#d6d6d6"/>
<g transform="translate(19 12) scale(0.8)" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[glyph]}</g>
<text x="19" y="56" font-family="{FONT}" font-size="11" font-weight="700" fill="#191919">{tspans(tl, 19, 13.5)}</text>
<text x="19" y="{ay}" font-family="{FONT}" font-size="8.5" fill="#555555">{tspans(al, 19, 11)}</text>
</svg>
'''
    path.write_text(svg, encoding="utf-8")


def wide_tile(path, title, subtitle, area):
    _, colour, glyph = AREAS[area]
    accent, tint, ink = PALETTE[colour]
    W, H = 220, 70
    tl = wrap(title, 150, 3, 11.5, True)
    ty = {1: 30, 2: 24, 3: 18}[len(tl)]
    sy = ty + 13.5 * (len(tl) - 1) + 15
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}">
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="6"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{tint}"/><rect width="6" height="{H}" fill="{accent}"/></g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="6" fill="none" stroke="#d6d6d6"/>
<g transform="translate(16 19)" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[glyph]}</g>
<text x="60" y="{ty}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#191919">{tspans(tl, 60, 13.5)}</text>
<text x="60" y="{sy}" font-family="{FONT}" font-size="9" fill="#555555">{escape(wrap(subtitle, 148, 1, 9)[0])}</text>
</svg>
'''
    path.write_text(svg, encoding="utf-8")


# --------------------------------------------------------------------------
# README text
# --------------------------------------------------------------------------
def link(title, url):
    return f"[{title}]({url})" if url else title


def img(file, alt, width):
    return f'<img src="assets/covers/{file}" width="{width}" alt="{escape(alt, quote=True)}">'


def book_table(area):
    rows = [b for b in BOOKS if b[4] == area]
    if not rows:
        return ""
    out = ["**Books**", "", "| Cover | Book | Level | Access | About |", "|:-:|---|---|---|---|"]
    for bid, title, authors, url, _, level, access, note in rows:
        out.append(f"| {img(bid + '.svg', title, 72)} | {link(title, url)}<br><sub>{authors}</sub> | {level} | {access} | {note} |")
    return "\n".join(out) + "\n"


def course_table(area):
    rows = [c for c in COURSES if c[4] == area]
    if not rows:
        return ""
    out = ["**Courses**", "", "| | Course | About |", "|:-:|---|---|"]
    for cid, title, provider, url, _, note in rows:
        out.append(f"| {img(cid + '.svg', title, 150)} | {link(title, url)}<br><sub>{provider}</sub> | {note} |")
    return "\n".join(out) + "\n"


def chart(name, alt):
    return f'<p align="center"><img src="assets/charts/{name}.svg" alt="{alt}" width="760"></p>\n'


SECTIONS = {
    "tools": ("Everything else in this list assumes you can write Python, use Git and the command line, "
              "and query data with SQL. NumPy, pandas and a plotting library are the daily working set.", ""),
    "math": ("Three areas of mathematics carry most of machine learning. Linear algebra describes data and "
             "model parameters, calculus gives the gradients that training follows, and probability turns "
             "predictions into losses that can be minimized.", '''```mermaid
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

''' + chart("gradient-descent", "Gradient descent and momentum paths on a quadratic bowl")),
    "stats": ("Statistics is the discipline of reasoning from a sample to a population while being honest "
              "about uncertainty. Probability is its language.", '''```mermaid
flowchart LR
  P["Population<br/>unknown quantity"] -->|sampling| S["Sample data"]
  S --> E["Estimate<br/>mean, proportion, effect"]
  E --> U["Uncertainty<br/>standard error, interval, posterior"]
  U --> D["Decision<br/>test, forecast, action"]
  M["Model assumptions"] -.-> E
  M -.-> U
```

The central limit theorem explains why the normal distribution appears so often: averages of many independent draws become approximately normal even when the underlying data are skewed.

''' + chart("central-limit-theorem", "Distribution of sample means approaching a normal curve")),
    "ds": ("Data science is a loop rather than a pipeline: each step tends to send you back to an earlier one. "
           "Most of the time goes into getting, cleaning and understanding data.", '''```mermaid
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
'''),
    "ml": ("Classical machine learning covers models that learn from structured data: linear models, trees and "
           "ensembles, kernel methods and clustering. On tabular data these methods are still very hard to beat.", '''```mermaid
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

''' + chart("bias-variance", "Polynomial fits and training versus validation error by model complexity")),
    "dl": ("Deep learning stacks many differentiable layers and trains them end to end with gradient descent. "
           "The same training loop underlies every architecture below.", '''```mermaid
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

''' + chart("activation-functions", "Sigmoid, tanh, ReLU and GELU with their derivatives")),
    "nlp": ("Modern language models are decoder-only transformers trained to predict the next token, then "
            "adapted to follow instructions. The block below is repeated dozens of times in a real model.", '''```mermaid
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

''' + chart("scaling-laws", "Predicted loss versus model size for three compute budgets")),
    "cv": ("Computer vision models map pixels to features and features to answers at increasing levels of detail: "
           "what is in the image, where it is, and which pixels belong to it.", '''```mermaid
flowchart LR
  IMG["Image"] --> BB["Backbone<br/>CNN or ViT"] --> FEAT["Features"]
  FEAT --> C1["Classification<br/>what is in the image"]
  FEAT --> C2["Detection<br/>boxes: YOLO, Faster R-CNN"]
  FEAT --> C3["Segmentation<br/>pixel masks: U-Net, SAM"]
  TXT["Text"] --> TE["Text encoder"]
  FEAT -.-> CLIP["Shared image-text space<br/>CLIP"]
  TE -.-> CLIP
```
'''),
    "gen": ("Generative models learn the distribution of the data so they can sample new examples. "
            "The families differ in how they make that distribution tractable.", '''```mermaid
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

''' + chart("diffusion-forward", "Two-moons data progressively turned into Gaussian noise")),
    "rl": ("In reinforcement learning an agent learns from rewards it receives for its own actions, "
           "with no labelled answers.", '''```mermaid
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

''' + chart("bandit-exploration", "Average reward for epsilon-greedy agents with three exploration rates")),
    "graph": ("Graph neural networks learn from data defined by relationships: molecules, social networks, "
              "knowledge graphs. Each layer lets a node gather messages from its neighbours.", '''```mermaid
flowchart LR
  N1["Neighbour 1"] -->|message| AGG["Aggregate<br/>sum, mean or attention"]
  N2["Neighbour 2"] -->|message| AGG
  N3["Neighbour 3"] -->|message| AGG
  SELF["Node state"] --> UPD["Update"]
  AGG --> UPD --> NEW["New node state"]
```
'''),
    "apps": ("Most real LLM systems combine a model with retrieval, tools and evaluation. Retrieval-augmented "
             "generation grounds answers in your own documents; agents let the model act in a loop.", '''```mermaid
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
'''),
    "mlops": ("A model is only useful once it runs reliably for real users. MLOps covers the system around the "
              "model: data pipelines, tracking, deployment and monitoring.", '''```mermaid
flowchart TB
  DATA["Data pipelines<br/>ingest, validate"] --> FE["Features"] --> TRN["Training<br/>experiment tracking"] --> REG["Model registry"] --> DEP["Deployment<br/>batch, API, edge"] --> MON["Monitoring<br/>drift, latency, quality"]
  MON -->|retraining trigger| DATA
```
'''),
}

ORDER = ["tools", "math", "stats", "ds", "ml", "dl", "nlp", "cv", "gen", "rl", "graph", "apps", "mlops"]


def anchor(text):
    import re
    return re.sub(r"[^a-z0-9 -]", "", text.lower()).replace(" ", "-")


def build_readme():
    parts = []
    parts.append("""# AI and Data Science Resources

A study guide to artificial intelligence and data science, organized from foundations to current research. Each area opens with a short explanation and a diagram of how its ideas connect, followed by the books and courses that teach it. Research papers are listed separately in chronological order, so the development of the field can be read as a sequence.

Most of the material is free online. Where a book is paid, the table says so.

## Contents

- [How the field fits together](#how-the-field-fits-together)
""")
    for i, key in enumerate(ORDER, 1):
        title = AREAS[key][0]
        parts.append(f"- [{i}. {title}](#{anchor(f'{i}. {title}')})\n")
    parts.append("""- [Research papers in chronological order](#research-papers-in-chronological-order)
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

""")
    for i, key in enumerate(ORDER, 1):
        title = AREAS[key][0]
        intro, body = SECTIONS[key]
        parts.append(f"## {i}. {title}\n\n{intro}\n\n")
        if body:
            parts.append(body + "\n")
        bt, ct = book_table(key), course_table(key)
        if bt:
            parts.append(bt + "\n")
        if ct:
            parts.append(ct + "\n")

    # Papers
    parts.append("""## Research papers in chronological order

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

""")
    for era, papers in ERAS:
        parts.append(f"### {era}\n\n| Year | Paper | Contribution |\n|:-:|---|---|\n")
        for year, title, authors, url, note in papers:
            parts.append(f"| {year} | [{title}]({url})<br><sub>{authors}</sub> | {note} |\n")
        parts.append("\nNewer work: [Hugging Face Papers](https://huggingface.co/papers) and [alphaXiv](https://www.alphaxiv.org/) track recent preprints.\n\n" if era.startswith("Language") else "\n")

    parts.append("""## Papers by topic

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

""")

    # Channels
    parts.append("## YouTube channels\n\n")
    groups = []
    for c in CHANNELS:
        if c[2] not in groups:
            groups.append(c[2])
    for g in groups:
        parts.append(f"**{g}**\n\n| | Channel | About |\n|:-:|---|---|\n")
        for handle, name, grp, note in CHANNELS:
            if grp == g:
                parts.append(f"| {img('yt-' + handle.lower() + '.svg', name, 150)} | [{name}](https://www.youtube.com/@{handle}) | {note} |\n")
        parts.append("\n")

    parts.append("## Websites, blogs and newsletters\n\n")
    groups = []
    for s in SITES:
        if s[3] not in groups:
            groups.append(s[3])
    for g in groups:
        parts.append(f"**{g}**\n\n| | Resource | About |\n|:-:|---|---|\n")
        for sid, name, url, grp, note in SITES:
            if grp == g:
                parts.append(f"| {img('web-' + sid + '.svg', name, 150)} | [{name}]({url}) | {note} |\n")
        parts.append("\n")

    parts.append("## Practice\n\nDatasets, competitions and exercises for applying what the sections above teach.\n\n| | Resource | About |\n|:-:|---|---|\n")
    for pid, name, url, note in PRACTICE:
        parts.append(f"| {img('practice-' + pid + '.svg', name, 150)} | [{name}]({url}) | {note} |\n")

    parts.append("""
## Contributing

Suggestions and corrections are welcome. Resources are stored in `tools/build.py`; see [CONTRIBUTING.md](CONTRIBUTING.md) for how to add one and regenerate this page.

## License

The selection, notes, diagrams and charts in this repository are released under [CC0 1.0](LICENSE). The linked books, papers, courses and videos belong to their authors.
""")
    (ROOT / "README.md").write_text("".join(parts), encoding="utf-8")


def domain(url):
    return url.split("//", 1)[1].split("/", 1)[0].removeprefix("www.")


def build_tiles():
    for f in COVERS.glob("*.svg"):
        f.unlink()
    for bid, title, authors, url, area, *_ in BOOKS:
        book_tile(COVERS / f"{bid}.svg", title, authors, area)
    for cid, title, provider, url, area, note in COURSES:
        wide_tile(COVERS / f"{cid}.svg", title, provider, area)
    for handle, name, grp, note in CHANNELS:
        wide_tile(COVERS / f"yt-{handle.lower()}.svg", name, f"@{handle}", "video")
    for sid, name, url, grp, note in SITES:
        wide_tile(COVERS / f"web-{sid}.svg", name, domain(url), "web")
    for pid, name, url, note in PRACTICE:
        wide_tile(COVERS / f"practice-{pid}.svg", name, domain(url), "practice")


if __name__ == "__main__":
    build_tiles()
    build_readme()
    n = len(list(COVERS.glob("*.svg")))
    print(f"README.md written; {n} images in assets/covers/")
