\# Algorithm Blocks for LaTeX



\## Algorithm 1: MHSA-BiLSTM Training and Evaluation



\### Purpose



This algorithm describes the temporal API-call sequence detection pipeline using the Multi-Head Self-Attention Bidirectional LSTM model.



\### LaTeX Algorithm Draft



```latex

\\begin{algorithm}\[t]

\\caption{MHSA-BiLSTM Training and Evaluation for API-Call Sequence Detection}

\\label{alg:mhsa\_bilstm}

\\begin{algorithmic}\[1]

\\Require API-call sequences $\\mathcal{X}=\\{x\_i\\}\_{i=1}^{N}$, labels $\\mathcal{Y}=\\{y\_i\\}\_{i=1}^{N}$, vocabulary size $V$, sequence length $L$, training epochs $E$

\\Ensure Trained temporal detector $f\_{\\theta}$ and evaluation metrics



\\State Remove duplicate samples and split $\\mathcal{X}, \\mathcal{Y}$ into training, validation, and test sets

\\State Convert each API-call sequence $x\_i$ into a fixed-length token sequence of length $L$

\\State Initialize embedding layer with vocabulary size $V$

\\State Initialize BiLSTM layer with hidden dimension $h$

\\State Initialize multi-head self-attention layer with $H$ attention heads

\\State Initialize fully connected classifier with dropout regularization



\\For{epoch $=1$ to $E$}

&#x20;   \\For{each mini-batch $(X\_b, Y\_b)$ in the training set}

&#x20;       \\State Compute token embeddings $Z\_b \\leftarrow \\mathrm{Embedding}(X\_b)$

&#x20;       \\State Compute bidirectional temporal representation $B\_b \\leftarrow \\mathrm{BiLSTM}(Z\_b)$

&#x20;       \\State Compute attention-enhanced representation:

&#x20;       \\\[

&#x20;       A\_b = \\mathrm{MultiHeadAttention}(B\_b, B\_b, B\_b)

&#x20;       \\]

&#x20;       \\State Apply residual connection and layer normalization:

&#x20;       \\\[

&#x20;       R\_b = \\mathrm{LayerNorm}(B\_b + A\_b)

&#x20;       \\]

&#x20;       \\State Apply mean-max pooling over temporal dimension:

&#x20;       \\\[

&#x20;       P\_b = \[\\mathrm{MeanPool}(R\_b); \\mathrm{MaxPool}(R\_b)]

&#x20;       \\]

&#x20;       \\State Predict malware probability:

&#x20;       \\\[

&#x20;       \\hat{Y}\_b = \\sigma(WP\_b + b)

&#x20;       \\]

&#x20;       \\State Compute binary cross-entropy loss:

&#x20;       \\\[

&#x20;       \\mathcal{L} = -\\frac{1}{m}\\sum\_{j=1}^{m}

&#x20;       \\left\[y\_j\\log(\\hat{y}\_j)+(1-y\_j)\\log(1-\\hat{y}\_j)\\right]

&#x20;       \\]

&#x20;       \\State Update model parameters $\\theta$ using backpropagation

&#x20;   \\EndFor



&#x20;   \\State Evaluate $f\_{\\theta}$ on the validation set

&#x20;   \\State Save the model checkpoint if validation performance improves

\\EndFor



\\State Load the best validation checkpoint

\\State Evaluate on the test set using accuracy, balanced accuracy, recall, specificity, FPR, FNR, MCC, ROC-AUC, PR-AUC, and latency

\\State Extract attention weights for explainability analysis

\\State \\Return trained model $f\_{\\theta}$, test metrics, and attention evidence

\\end{algorithmic}

\\end{algorithm}

```



\### Paper Explanation



Algorithm 1 summarizes the training and evaluation process of the MHSA-BiLSTM temporal detector. API-call sequences are first embedded into dense vector representations and passed through a BiLSTM layer to capture bidirectional temporal dependencies. A multi-head self-attention layer is then applied to identify important sequence regions. The attention-enhanced output is combined with the BiLSTM representation through residual connection and layer normalization. Mean-max pooling is used to preserve both average sequence behavior and high-activation suspicious patterns. The final classifier outputs a malware probability, which is optimized using binary cross-entropy loss. The best validation checkpoint is selected and evaluated using security-sensitive metrics such as balanced accuracy, malware recall, benign specificity, FPR, FNR, MCC, ROC-AUC, PR-AUC, and inference latency.



\---



\## Algorithm 2: FIBF Window-Level Risk Scoring and Threshold Decision



\### Purpose



This algorithm describes the safe File Integrity Behavioral Fingerprinting pipeline used for host and Ubuntu VM validation.



\### LaTeX Algorithm Draft



```latex

\\begin{algorithm}\[t]

\\caption{FIBF Window-Level Risk Scoring and Threshold Decision}

\\label{alg:fibf\_risk}

\\begin{algorithmic}\[1]

\\Require Raw file-system event stream $\\mathcal{E}$, window size $\\Delta t$, threshold $\\tau$

\\Ensure Window-level FIBF predictions and behavioral evidence



\\State Initialize empty window feature table $\\mathcal{W}$

\\State Monitor controlled directories for file events:

\\\[

e \\in \\{\\mathrm{created}, \\mathrm{modified}, \\mathrm{moved}, \\mathrm{deleted}\\}

\\]

\\State Record timestamp, event type, source path, destination path, file extension, file size, and monitored area



\\State Partition event stream $\\mathcal{E}$ into fixed-length time windows of size $\\Delta t$



\\For{each window $w\_k$}

&#x20;   \\State Compute total event count:

&#x20;   \\\[

&#x20;   n\_k = |\\mathcal{E}\_{w\_k}|

&#x20;   \\]

&#x20;   \\State Compute event rate:

&#x20;   \\\[

&#x20;   r\_k = \\frac{n\_k}{\\Delta t}

&#x20;   \\]

&#x20;   \\State Count created, modified, moved/renamed, and deleted events

&#x20;   \\State Count unique files touched within the window

&#x20;   \\State Count extension-changing rename events

&#x20;   \\State Count suspicious extension markers

&#x20;   \\State Count temporary staging and deletion behavior

&#x20;   \\State Compute additional behavioral statistics such as filename entropy, path depth, and file-size variation



&#x20;   \\State Compute normalized FIBF risk score:

&#x20;   \\\[

&#x20;   S\_k =

&#x20;   \\alpha\_1\\phi(r\_k) +

&#x20;   \\alpha\_2\\phi(m\_k) +

&#x20;   \\alpha\_3\\phi(c\_k) +

&#x20;   \\alpha\_4\\phi(d\_k) +

&#x20;   \\alpha\_5\\phi(g\_k) +

&#x20;   \\alpha\_6\\phi(s\_k)

&#x20;   \\]

&#x20;   where $m\_k$ is modification count, $c\_k$ is creation count, $d\_k$ is deletion count, $g\_k$ is extension-change count, $s\_k$ is suspicious-extension count, and $\\phi(\\cdot)$ denotes normalization.



&#x20;   \\If{$S\_k \\geq \\tau$}

&#x20;       \\State Assign prediction $\\hat{y}\_k \\leftarrow \\mathrm{suspicious}$

&#x20;   \\Else

&#x20;       \\State Assign prediction $\\hat{y}\_k \\leftarrow \\mathrm{benign}$

&#x20;   \\EndIf



&#x20;   \\State Store window features, risk score, prediction, and supporting behavioral evidence in $\\mathcal{W}$

\\EndFor



\\State Tune threshold $\\tau$ using balanced accuracy, FPR, FNR, and MCC

\\State Validate the selected threshold on host and Ubuntu VM controlled simulations

\\State \\Return window-level predictions, tuned threshold, metrics, and interpretable behavioral evidence

\\end{algorithmic}

\\end{algorithm}

```



\### Paper Explanation



Algorithm 2 summarizes the FIBF behavioral risk-scoring process. A file-system monitor records harmless dummy file events from controlled benign and suspicious folders. The raw event stream is divided into fixed-length time windows. For each window, interpretable behavioral features are extracted, including event rate, modification count, creation count, deletion count, rename activity, extension-changing operations, suspicious extension markers, temporary staging behavior, path statistics, and file-size statistics. A normalized FIBF risk score is computed from these behavioral indicators. The final decision is made using a tuned threshold. In the controlled host and Ubuntu VM experiments, a threshold of 0.55 separated benign and suspicious windows. This algorithm is designed for safe validation and does not execute real ransomware or destructive payloads.



\---



\## Short Figure/Algorithm Placement Note



Suggested placement in paper:



\* Algorithm 1 should be placed in Section IV after the MHSA-BiLSTM architecture explanation.

\* Algorithm 2 should be placed in Section IV after the FIBF feature extraction and decision logic explanation.

\* Fig. 1 should appear before Algorithm 1.

\* Fig. 2 should appear before or after Algorithm 2.



