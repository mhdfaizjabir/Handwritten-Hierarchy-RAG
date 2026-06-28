Neural Networks
and
Deep Learning
(sem-7 notes)

<description>
Abstract background with pink and light purple organic shapes and a central golden-brown concentric line pattern.
</description>

[signature: sriram]


![Abstract illustration combining neural networks and deep learning concepts with artistic lines and shapes.](images/NNDL/page_1_picture_1.jpg)

<mark>What is a NN?</mark>

$\rightarrow$ complex, nonlinear, parallel.
$\rightarrow$ Can organize its constituents.
$\rightarrow$ can make a representation.

A neural network is a massively parallel distributed processor made up of simple processing units, which has a natural <sup>natural tendency</sup> propensity for storing experiential knowledge and making it available for use.

the purpose of learning algo's is to modify synaptic weights of the network in an orderly fashion to achieve the desired objective.

<u><mark>Benefits of neural networks</mark></u>

$\rightarrow$ Generalized.
$\rightarrow$ Nonlinearity.
$\rightarrow$ I/O mapping - [tabula rasa learning].
$\rightarrow$ Adaptivity [plasticity and ridgidity].
$\rightarrow$ evidential response [confidence of output]
$\rightarrow$ Contextual information.
$\rightarrow$ Fault tolerance.
$\rightarrow$ VLSI implementability.
$\rightarrow$ Uniformity of analysis and design.


![Figure on page 2](images/NNDL/page_2_picture_1.jpg)

Models of a neuron.

## Deterministic model:-

1) Synapses/ Connecting links.
    -> input signal
    -> weight

2) Adder.
    -> linear combiner.

3) Activation function / Squashing function.
    -> limits the permissible amplite range of output to a finite value.
    -> the net input of activation function can be lowered or increased through bias.
    -> bias modifies the relationship between induced local field and activation function.

## <u>Types of activation functions</u>

1) Threshold function / Heaviside function.
2) Piecewise linear function (unity amplification in a range)
3) Sigmoid function.
    $$ \delta(x) = \frac{1}{1 + e^{-ax}} $$ [a = slope parameter]
    a $\approx$ infinity => Sigmoid $\approx$ threshold function.


![Figure on page 3](images/NNDL/page_3_picture_1.jpg)

<u>Stochastic model of neuron</u>

* McCulloch-Pitts model activation (like a biological neuron)
* Neuron is permitted to be in one of the two states +1 or -1.
* Decision to fire neuron is probabilistic.

$$ P(x) = \frac{1}{1 + e^{-x/T}} $$ [T = pseudotemperature]

T controls the noise level (uncertainty) in firing.
T $\rightarrow$ 0 $\Rightarrow$ Noiseless (deterministic)

<u>Neural Network as a directed graph</u>

* Signal flow graph is an elegant representation
* It is a network of directed links (branches) connected at certain points called Nodes.
* 3 Rules for signal flow:
    (i) Direction of arrow on the link.
    2 types of links: 1) Synaptic link (linear)
    2) Activation link (nonlinear)

    (ii) Node signal = algebraic sum of all signals entering the node.
    (synaptic convergence)


![Figure on page 4](images/NNDL/page_4_picture_1.jpg)

(iii) Signal at a node is transmitted to each outgoing link originating from that node, and is entirely independent of the transfer links (synaptic divergence)

# <u>Mathematical definition of a neural network:</u>

Neural network is a directed graph of nodes with interconnecting synaptic and activation links.

(i) Each neuron has a set of synaptic links and an externally applied bias. bias is an external synaptic link at fixed weight 1.

(ii) Synaptic links of a neuron weigh their respective input signals.

(iii) weighted sum of input signals defines the induced local field.

(iv) Activation link squashes the induced local field to produce an output.

```mermaid
graph LR
    x0["x₀ = +1"] -- "w₀ = bₖ" --> v(( ))
    x1["x₁"] -- "wₖ₁" --> v
    x2["x₂"] -- "wₖ₂" --> v
    dots["⋮"] -- " " --> v
    xn["xₙ"] -- "wₖₙ" --> v
    v -- "φ(.)" --> yk["yₖ"]
    
    subgraph Label
    direction TB
    v
    end
    
    style v fill:#fff,stroke:#000
    style Label fill:none,stroke:none
    
    v -.-> vk_text["vₖ"]
```

Signal-flow graph.


![Figure on page 5](images/NNDL/page_5_picture_1.jpg)

<mark>Feedback:-</mark>

exists in dynamic system whenever the output of an element partially influences the input applied to that particular element.

Creates closed paths for transmission of signals around the system.

```mermaid
graph LR
    Xj["x<sub>j</sub>(n)"] --- Node1(( ))
    Node1 --> Node2(( ))
    Node2 -- "A" --> Yk["y<sub>k</sub>(n)"]
    Yk -- "B" --> Node2
```

$$y_k(n) = A[x'_j(n)]$$

forward path is A, feedback path is B.

$$x'_j(n) = x_j(n) + B[y_k(n)]$$
$$\Rightarrow y_k(n) = \frac{A}{1 - AB} [x_j(n)]$$

$\frac{A}{1 - AB}$ closed loop operator.
$AB$ is open loop operator.
Non Commutative:- $AB \neq BA$

$$\frac{A}{1 - AB} = \frac{\omega}{1 - \omega z^{-1}} = \omega (1 - \omega z^{-1})^{-1}$$
$$= \omega \sum_{l=0}^{\infty} \omega^l z^{-l} \text{ [Binomial expansion]}$$

$$\Rightarrow y_k(n) = (\omega \sum \omega^l z^{-l}) [x_j(n)]$$
$$= \omega \sum \omega^l x_j(n-l) [x_j(n)]$$
$$= \sum \omega^{l+1} x_j(n-l)$$


![Figure on page 6](images/NNDL/page_6_picture_1.jpg)

Graph showing a decaying curve labeled "Stable" for $|\omega| < 1$
Graph showing a linearly increasing line for $|\omega| = 1$
Graph showing an increasing curve labeled "unstable." for $|\omega| > 0$

When $|\omega| < 1$, it is infinite memory, memory is fading.

Analysis of feedback system is hard because the neural network construction is non linear.

```mermaid
graph LR
    A(( )) -- x_i(n) --> B(( ))
    B -- x'_j(n) --> C(( ))
    C -- w --> D(( ))
    D -- y_k(n) --> E(( ))
    D -. z^-1 .-> B
```

Infinite duration impulse response filter


![Figure on page 7](images/NNDL/page_7_picture_1.jpg)

<u>Network Architectures</u> [input layer is not counted]

i) Single-layer Neural networks.
- 1 input layer (source layer)
- 1 output layer (computation layer)
- Strictly feedforward / acyclic.

(ii) Multilayer feedforward Networks.
- one or more hidden layers
- enables to extract higher order statistics.

(iii) Recurrent networks.
- Has atleast one feedback loop -
- feedback loops involve unit delay element ($z^{-1}$) which result in non linear dynamic behavior.

<u>Knowledge Representation</u>

Knowledge refers to stored information or models used by a machine to interpret predict and appropriately respond to the outside world.

Characteristics of knowledge representation:-
(i) What information is made explicit.
(ii) How is it encoded.


![Figure on page 8](images/NNDL/page_8_picture_1.jpg)

# 4 Rules in knowledge representation:

1) Similar inputs from similar classes should produce similar representations in the network.

2) Items of different classes should be given different representations.

3) If a particular feature is important, a large number of neurons should be involved in that representation.

4) Prior info and invariances should be built into the network to make the learning process accurate and better.

## AI and neural networks

![Figure on page 9 under 'AI and neural networks'](images/NNDL/page_9_picture_1.jpg)

**Capabilities of AI:**
* Store knowledge
* apply knowledge
* acquire new knowledge.

**Key components of AI:**
* (i) Representation (declarative, procedural)
* (ii) Reasoning (ability to solve problems)
* (iii) Learning.

| A I                              | N N                                               |
| -------------------------------- | ------------------------------------------------- |
| -> symbolic<br/>representations  |                                                   |
| -> sequential processing         | -> Parallel distributed processing<br/>(flexible) |
| -> quasilinguistic<br/>structure |                                                   |
| -> top down                      | -> bottom up                                      |


![Table on page 10](images/NNDL/page_10_table_1.jpg)

# Learning Process

$\rightarrow$ learning happens through an interactive process of adjustments of weights and biases.

$\rightarrow$ Mendel and Mclaren's definition of learning in an NN:
> a process by which free parameters of a neural network are adapted through a process of stimulation by the environment in which the network is embedded. The type of learning is determined by the manner parameter change takes place.

$\rightarrow$ events in learning process:
- (i) stimulation by the environment
- (ii) changes in free parameters.
- (iii) new way of responding.

$\rightarrow$ A set of well-defined rules for this learning problem is called a learning algorithm.


![Figure on page 11](images/NNDL/page_11_picture_1.jpg)

# Error correction learning

* Consider the signal flow graph below:

```mermaid
graph LR
    X1(( )) -- "w_k1(n)" --> V(( ))
    X2(( )) -- "w_k2(n)" --> V
    X3(( )) --> V
    Xn(( )) --> V
    
    V -- "φ(·)" --> Y(( ))
    Y -- "-1" --> E(( ))
    D(( )) -- "" --> E
    
    E -- "" --> V
    
    subgraph Inputs
    X1
    X2
    X3
    Xn
    end
    
    Inputs -- "x(n)" --- Inputs
    
    V(( )) -- "v_k(n)" --- V
    Y(( )) -- "y_k(n)" --- Y
    D(( )) -- "d_k(n)" --- D
    E(( )) -- "e_k(n)" --- E
```

* The output signal $y_k(n)$ is compared to the desired output $d_k(n)$, and an error signal is produced.
* This error signal actuates a control mechanism.
* Control mechanism supplies a sequence of corrective adjustments to the synaptic weights of neuron $k$.
* The purpose of these corrective adjustments is to make $y_k(n)$ come closer to the desired response $d_k(n)$.
* A performance measure called cost function should be minimized in this process.
* $\mathcal{E}(n) = \frac{1}{2} e_k^2(n) \rightarrow$ instantaneous value of error energy
* Process continues until the system reaches a steady state.
*


![Figure on page 12](images/NNDL/page_12_picture_1.jpg)

$\rightarrow \Delta w_{kj} = \eta e_k(n)x_j(n)$

$\eta$ :- A positive constant called learning rate parameter.

$\rightarrow$ Condition \*\*\*\*\* :- It is presumed that the error signal is directly measurable.

$\rightarrow$ A supply of desired responses should be fed to the neuron k.

-s The synaptic adjustments are local around neuron k.

$\rightarrow w_{kj}(n+1) = w_{kj}(n) + \Delta w_{kj}$

$\rightarrow$ It is a closed loop feedback system.

$\rightarrow$ the stability of the learning process is determined by $\eta$.


![Figure on page 13](images/NNDL/page_13_picture_1.jpg)

<u>**Memory based learning.**</u>

*   Post experiences are stored explicitly as correctly classified I/O examples.
*   Classification of a new data is done by retrieving and analyzing the training data in the local neighborhood of it.

*   One variant of it is called neighbour rule.
*   the euclidean distance of test vector to all other training vectors is calculated and the least one is selected to be the neighbor.
*   The class of test data is the same as that of it's neighbour.

*   This rule is independant of the underlying distribution.
*   the error is twice the Baye's probability error. <sup>(best possible case)</sup>
*   It means half the classification information as the training size approaches infinitely large, is contained in the nearest neighbour.

*   A variation of this is kNN, which identifies the K patterns nearest to it, and uses a majority vote to make the classification.
*   It also


![Figure on page 14](images/NNDL/page_14_picture_1.jpg)

<u>Hebbian learning.</u>

→ Proposes associative learning which would result in enduring modification in the activity pattern of neural network.

→ If neurons on either side of a synapse are fired simultaneously, the synapse strength is increased.

→ If they are activated asynchronously, then that synapse is weakened or eliminated.

→ Such a synapse is called a hebbian synapse.

→ Synaptic efficiency depends on the correlation between presynaptic and postsynaptic activities.

→ This mechanism is time dependant highly local and strongly interactive.

→ This mechanism is conjunctional, presynaptic and post synaptic signals should occur within a short interval of time.

→


![Figure on page 15](images/NNDL/page_15_picture_1.jpg)

# Synaptic enhancement and Depression

$\rightarrow$ negatively correlated activity produces synaptic weakening
$\rightarrow$ 3 types of synaptic modifications:-
(i) Hebbian
(ii) anti-Hebbian
(iii) non-Hebbian.

## weight adjustment in Hebbian model:-
$$\Delta w_{jk}(n) = F(y_k(n), x_j(n))$$

## 2 forms of Hebbian learning:-

![Figure on page 16 under '2 forms of Hebbian learning:-'](images/NNDL/page_16_picture_1.jpg)

(i) Hebb's hypothesis:- $\Delta w_{jk}(n) = \eta y_k(n) x_j(n)$
(activity product rule)

(ii) Covariance hypothesis:- $\Delta w_{ij} (x_j - \bar{x}) (y_i - \bar{y})$

Hebb's hypothesis has a problem of getting saturated with excessive activity and thus no more info can be spent, selectivity will be lost. (i.e) convergence is not possible.

In Covariance hypothesis, the average values $\bar{x}$ and $\bar{y}$ constitute presynaptic and postsynaptic thresholds. It allows for convergence when $x_k = \bar{x}$ or $y_j = \bar{y}$ synaptic potentiation and synaptic depression can be predicted.

Synaptic enhancement happens when $x_j > \overline{x}$ and $y_k > \overline{y}$.
Synaptic depression happens when $x_j > \overline{x}$ and $y_k < \overline{y}$
or $x_j < \overline{x}$ and $y_k > \overline{y}$.

There is evidence for Hebbian learning in our Hippocampus.

<mark><u>Competitive learning</u></mark>

* The output neurons compete among themselves to become active.
* A single output neuron will be active at any given time.
* This makes competitive learning highly suited to discover statistically salient features.
* 3 important elements:-
    (i) A set of identical neurons with randomly distributed weights and respond differently to a given set of input patterns.
    (ii) There is a limit on the strength of each neuron.
    (iii) There should be a competing mechanism.
* Then, the neurons learn to specialize on ensembles of similar patterns becoming feature detectors.
* Feedforward connections from the previous layer are excitatory.
* Lateral connections among the neurons are inhibitory.


![Figure on page 17](images/NNDL/page_17_picture_1.jpg)

$\rightarrow$ The neuron with the highest induced local field $v_k$ is determined as the winner.

$\rightarrow$ the output of all other neurons is zero.

$$ y_k = \begin{cases} 1 & \text{if } v_k > v_j \text{ for all } j, j \neq k \\ 0 & \text{else} \end{cases} $$

$v_k$ represents the combined action of all the forward and feedback inputs to neuron $k$.

each neuron has a fixed amount of weight distributed among its synapses:
$$ \sum w_{kj} = 1 \quad \text{for all } k. $$

During learning process, weights are shifted from the inactive input nodes to the active ones.

$$ \Delta w_{kj} = \begin{cases} \eta (x_j - w_{kj}) & \text{if } k \text{ wins} \\ 0 & \text{else} \end{cases} $$

$\rightarrow$ Each output neuron discovers a cluster of input patterns.

$\rightarrow$ For the network to be stable, the input patterns must fall into distinct groups.


![Figure on page 18](images/NNDL/page_18_picture_1.jpg)

# Boltzmann Learning

![Figure on page 19 under 'Boltzmann Learning'](images/NNDL/page_19_picture_1.jpg)

$\rightarrow$ the neurons in this structure operate in a binary manner. They are in a +1 state or a -1 state.

$\rightarrow$ The machine is characterized by an energy function E.

$$ E = -\frac{1}{2} \sum_{j} \sum_{\substack{k \\ j \neq k}} w_{kj} x_k x_j $$

$\rightarrow$ The machine chooses a neuron at random and flips its state with some probability
$$ P(x_k \rightarrow -x_k) = \frac{1}{1 + e^{(-\Delta E_k / T)}} $$

$\Delta E_k$ is the energy change associated with a flip.

$\rightarrow$ with repeated application, the mode will soon reach a stable state.

$\rightarrow$ There are two modes of operation:
(i) Clamped condition: visible neurons are clamped onto specific states, hidden neurons are free
(ii) Free-running condition: all neurons are allowed to operate freely.

let,
$$ \rho_{kj}^{+} = \text{correlation of states of neuron } k \text{ and neuron } j \text{ in clamped condition} $$
$$ \rho_{kj}^{-} = \text{correlation of states of neurons } k, j \text{ in free-running condition} $$

$$ \Delta w_{kj} = \eta \left( \rho_{kj}^{+} - \rho_{kj}^{-} \right) $$

<u>**Credit-assignment problem**</u> for overall outcomes -

*   credit and blame are assigned to each internal decision which contributed to the outcome.
*   It is also called as the loading problem.
*   the actions mediate internal decisions and outcomes.
*   So, these are two subproblems:-
    (i) temporal credit assignment problem:-
    Credit is given to actions, involves the time when actions are given credit.
    (ii) structural credit assignment problem:-
    assigning credit to internal decisions (i.e) to the structures of actions generated by the system.


![Figure on page 20](images/NNDL/page_20_picture_1.jpg)

* This problem faced by distributed systems.
* It arises when error-correction learning is applied to multilayer feed forward network.

<u>Learning with a teacher</u>

training sample, defined as a function of the free parameters of the system. This function may be visualized as a multidimensional *error-performance surface* or simply *error surface*, with the free parameters as coordinates. The true error surface is averaged over all possible input-output examples. Any given operation of the system under the

```mermaid
graph LR
    Env[Environment] -- "Vector describingstate of theenvironment" --> T[Teacher]
    Env -- "Vector describingstate of theenvironment" --> LS[Learningsystem]
    T -- "Desiredresponse" --> Sum((Σ))
    LS -- "Actualresponse" --> Sum
    Sum -- "Error signal" --> LS
    
    style Env stroke:#333,stroke-width:1px
    style T stroke:#333,stroke-width:1px
    style LS stroke:#333,stroke-width:1px
    style Sum stroke:#333,stroke-width:1px
```
**FIGURE 2.6** Block diagram of learning with a teacher.

* Also called as supervised learning.
* The teacher is assumed to have knowledge of the environment, represented as input output examples.
* The environment is unknown to the NN of interest.
* When teacher and NN are exposed to a training example vector, the difference of desired output and actual output are generated and an error signal is formed. This error signal and the training vector together influence the network parameters.


![Figure on page 21](images/NNDL/page_21_picture_1.jpg)

![Table on page 21](images/NNDL/page_21_table_1.jpg)

* The aim is to make the NN emulate the teacher.
* → The emulation will reach optimality in some statistical sense, and the teacher will be dispensed.
* → It is a closed loop feedback system.
* → The environment is not in the loop, so performance measure would be a cumulative of errors over the training sample.
* → This error function is a multidimensional surface.
* → Any operation under the teacher is represented as a point on the error surface.
* → To improve performance, the operative point has to successively move towards global minimum of the surface.
* → That point is identified through a gradient.
* → Gradient vector points in the direction of steepest descent.


![Figure on page 22](images/NNDL/page_22_picture_1.jpg)

<u>Learning without a teacher</u>
two subdivisions: (i) Reinforcement/Neurodynamic learning.
(ii) Unsupervised learning.

<u>Reinforcement learning</u>
* I/O mapping is performed through continued interaction with the environment.
* A scalar index of performance should be minimized.
* 2 scalar inputs: (i) Primary reinforcement signal from the environment
(ii) Heuristic reinforcement signal from the critic.
* instead of learning from each stimuli, the system observes a temporal sequence of stimuli recieved from the environment, and generates a heuristic reinforcement signal. (delayed reinforcement)
* the goal is to minimize the cost of a cumulative sequence of actions.
* this lets decide the actions that lead to the best performance, and feed them to the environment.

Why is it challenging?
(i) No teacher to provide a desired response at each step of the learning process.
(ii) A temporal credit assignment problem should be solved.


![Figure on page 23](images/NNDL/page_23_picture_1.jpg)

→ It is closely related to DP discovered by Bellmann.

## <u>Unsupervised Learning</u>

![Table on page 24 under '<u>Unsupervised Learning</u>'](images/NNDL/page_24_table_1.jpg)

→ Also called self organized learning.
→ No teacher, No critic.
→ Network has to learn a representation.
→ A task independent quality measure for that representation is used.
→ The network forms internal representations for encoding features of the input based on the statistical regularities.
→ It creates new classes automatically.
→ A competitive learning maybe used in the output layer.

# <u>Learning tasks</u>

$\rightarrow$ The choice of learning algorithm is influenced by the learning task.

## <u>Pattern Association.</u>

![Figure on page 25 under '<u>Pattern Association.</u>'](images/NNDL/page_25_picture_1.jpg)

$\rightarrow$ Associative memory is a distributive memory that learns by association.

$\rightarrow$ Two types of association:
* (i) <u>Auto association</u> (Unsupervised)
    $\rightarrow$ Patterns are stored by repeatedly presenting them to a network.
* (ii) <u>Hetero association</u> (Supervised)
    $\rightarrow$ Arbitrary inputs are paired up

2 phases:
* (i) Storage Phase: training of network
* (ii) Recall phase: retrieval of memorized pattern in response.

The number of patterns stored in associative memory is a measure of the storage capacity.

(rank)

<u>Pattern Recognition</u>

$\rightarrow$ Assigning a recieved pattern/signal to one of the prescribed no. of categories.
$\rightarrow$ It is statistical in nature.
$\rightarrow$ The patterns are represented as points in a multidimensional decision space.
$\rightarrow$ Decision space is divided into regions each with a class.
$\rightarrow$ Decision boundaries are determined by the training process.
$\rightarrow$ Two forms:
(i) Unsupervised followed by supervised.
$\downarrow$ (feature extraction) $\quad \downarrow$ (classification)
$\rightarrow$ Feature extraction is a transformation mapping the point $x$ (m dimensions) into an intermediate point $y$ in a $q$-dimensional feature space, $q < m$. This point is then mapped to an $r$-dimensional vector space where $r$ is the number of classes.
(ii) Using a single feedforward network using a supervised learning algo. Hidden layers perform the feature extraction.


![Figure on page 26](images/NNDL/page_26_picture_1.jpg)

<u>Function Approximation</u>

$\rightarrow$ Given a set of labelled examples
$$ \tau = \{(x_i, d_i)\}_{i=1}^N, \text{ an unknown function} $$
$f(\cdot)$ should be approximated $F(\cdot)$ such that
$$ ||F(x) - f(x)|| < \varepsilon \text{ for all } x. $$
this feature can be used in two ways:
(i) System identification:
error correction learning is done in a memoryless MIMO system.
(ii) Inverse system:
Given a trained MIMO system, $f^{-1}(\cdot)$ should be approximated
Useful for approximating $f^{-1}(\cdot)$ for complex functions


![Figure on page 27](images/NNDL/page_27_picture_1.jpg)

<u>Control</u>

*   NN can be used to control a part of system
*   The purpose of a controller is to provide appropriate the appropriate inputs to the plant in order to get the desired output.
*   To achieve this, Jacobian matrix is needed. (matrix of derivatives)
*   A neural network can be used for this purpose.
*   2 Approaches:
    (i) Indirect learning:
    First, a model is constructed to emulate the plant, and then J is estimated. These values are then used for the controller (the learned model is put in the system)
    (ii) Direct learning:
    Because the signs of the derivatives are known already, the model can be used to learn them from the plant directly.

Section 2.10 Learning Tasks

```mermaid
graph LR
    Ref[Reference signal d] --> Sum((Σ))
    Sum -->|Error signal e| Cont[Controller]
    Cont -->|Plant input u| Plant[Plant]
    Plant --> Out[Plant output y]
    Out --> Feedback[Unity feedback]
    Feedback --> Sum
    style Sum fill:none,stroke:#000
```

**FIGURE 2.13** Block diagram of feedback control system.

troller for the purpose of adjusting its free parameters. The primary objective of troller is to supply appropriate inputs to the plant to make its output y track erence signal **d**. In other words, the controller has to invert the plant's input-out avior.
We note that in Fig. 2.13 the error signal **e** has to propagate through the net


![Figure on page 28](images/NNDL/page_28_picture_1.jpg)

<u>Filtering</u>

*   Filter is something that extracts desired stuff from a set of noisy stuff.
*   A filter can be used to perform 3 basic tasks:
    (i) Filtering: extraction of information from data collected so far.
    (ii) Smoothing: data measured later can be used to obtain the information needed.
    (iii) Prediction: predict data at a time later than what info is available.

Blind signal separation problem.
Given an observation vector $x(n)$, the requirement is to recover the original signals that were linearly mixed by an unknown sensor to produce a $m \times 1$ observation vector.

```mermaid
graph LR
    subgraph Demixer ["DemixerW"]
    end
    
    X1["x<sub>1</sub>(n)"] --> Demixer
    X2["x<sub>2</sub>(n)"] --> Demixer
    X3["x<sub>3</sub>(n)"] --> Demixer
    Xm["x<sub>m</sub>(n)"] --> Demixer
    
    Demixer --> Y1["y<sub>1</sub>(n)"]
    Demixer --> Y2["y<sub>2</sub>(n)"]
    Demixer --> Y3["y<sub>3</sub>(n)"]
    Demixer --> Y4["y<sub>4</sub>(n)"]
    Demixer --> Ym["y<sub>m</sub>(n)"]
    
    style Demixer fill:none,stroke:#000,stroke-width:2px
```

y should be equivalent to vector [v]


![Figure on page 29](images/NNDL/page_29_picture_1.jpg)

<u>Prediction problem:</u>

The requirement is to predict $x(n)$ of a process given past values of the process uniformly spaced in time.

Non-linearity favors this application. But if the dynamic range of $\{x(n)\}$ is unknown a linear output unit is the preferred choice.

<mark>Beam forming</mark>
-> It is a spatial form of filtering.
-> It is used to distinguish between spatial properties of a target signal and background noise.
-> Why is beamforming complicated?
* Target signal originates from an unknown direction
* No prior info available on the interfering signals.
-> A neural network can be used for spatial filtering.
-> A Generalized sidelobe canceller is used
(GSLC).
-> Main Components of GSLC:-
(i) An array of antenna elements.
(ii) linear combiner of fixed weights that outputs desired response, with the mainlobe pointing in a particular direction.
(iii) A signal blocking matrix $C_a$ to cancel the interference leaking from the sidelobes of the radiation pattern of linear combiner.


![Figure on page 30](images/NNDL/page_30_picture_1.jpg)

(iv) A neural network with adjustable parameters

GSLC operates under the supervision of the linear combiner.


![Table on page 31](images/NNDL/page_31_table_1.jpg)

<u>**Memory**</u>

* memory and learning are intricately connected.
* Neural activities form a spatial pattern inside the memory that contains information about the stimulus.
* Thus memory transforms an activity pattern in the input space into another activity pattern in the output space. (It is through matrix multiplication). $Y = MX$.
* The weight matrix defines the overall connectivity between input and output layers of associative memory.

<u>**Correlation matrix memory**</u>

$$ \hat{M} = y_k x_k^T $$
$$ = \sum_{k=1}^m y_k x_k^T $$

<u>**Recall**</u>

$$ y = \hat{M} x_j $$
$$ \Rightarrow y = \sum_{k=1}^m y_k x_k^T x_j $$
$$ = \sum_{k=1}^m (x_k^T x_j) y_k $$
$$ = (x_j^T x_j) y_j + \sum_{\substack{k=1 \\ k \neq j}}^m (x_k^T x_j) = y_j + \sum_{\substack{k=1 \\ k \neq j}}^m (x_k^T x_j) $$

Consider $x_j$ to be normal vector (i.e.) $||x_j|| = 1$


![Figure on page 32](images/NNDL/page_32_picture_1.jpg)

(i.e) $y = y_j + v_i \rightarrow$ noise due to interference.
$\downarrow$
desired output

Now, for orthonormal vectors $x_k^T x_j = 0$ ($j \neq k$),

Thus $y = y_j$ [Orthogonal vectors do not interfere]

$y = (x_j^T x_j) y_j$ If they are not normal.

If they are normal, $y = y_j$

Thus, orthonormal vectors are preferred to have noiseless distortion-free output.

(i.e) the memory associates perfectly.

The number of independent vectors in a matrix defines the number of patterns that can be stored.

(i.e) The rank of the matrix.

(i.e) the storage capacity $\leq \min(l, m)$ [$l \times m$ matrix]

IRL, the key patterns are neither orthogonal, nor are highly separated, thus causing errors, because of which never seen or previously unassociated patterns may be recognized.


![Figure on page 33](images/NNDL/page_33_picture_1.jpg)

the closeness of patterns is given by $x_i^T x_j$

community is defined as the lower bound on $(x_i^T x_j) \ge r$

If $r$ is large, memory fails to distinguish patterns.

$x_j = x_0 + v$, $v$ is stochastic vector, then the memory
will likely recognize $x_0$, not $x_j$

$(x_0, y_0)$ is a pair of patterns never seen before.

This phenomenon is called animal logic.


![Table on page 34](images/NNDL/page_34_table_1.jpg)

<u>Adaptation</u>

-> spatiotemporal represents helps animals adapt.
-> In a nonstationary environment, the model can learn and freeze the weights.
-> But, the environment is usually nonstationary. i.e the statistics change.
-> Supervised learning fails here
-> An adaptive system on the other hand treats every distinct input as a novel one.
-> This is called continuous learning (or) learning-on-the-fly.
-> Linear combiners are designed to perform continuous learning.
-> statistical characteristics change slowly enough for the process to be considered pseudostationary over a window of short enough duration.
-> The network is then retrained at regular intervals to account for statistical fluctuations of incoming data.


![Figure on page 35](images/NNDL/page_35_picture_1.jpg)

<u># Deep Feed Forward Netwoors</u>

→ AKA multilayer perceptron.
→ Goal is to approximate function $f^*$ that maps $x$ to $y$
→ $y = f(x, \theta)$, $\theta$ = parameters that result in best appx.
→ No feedback connection (RNN).
→ $f = f^n(f^{n-1}(f^{n-2} \dots f^1(x)) \dots)$
$\underbrace{\hspace{15em}}_{\text{Chain Structures -}}$
length of chain gives the depth of the NN.

→ Training examples specify what the output layer must do
→ Learning algorithm specifies what the layers should do
→ As the training data is not shown to the inner layers, they are called as "hidden" layers.

→ Linear models; logistic regression, linear regression
- Cannot understand relationship between input variables.

→ To extend linear models, we apply linear models to nonlinear transformations of $x$.

<u>## Universal Approximation Theorem</u>
→ Neural networks can approximate any kind of functions provided they are large enough.


![Figure on page 36](images/NNDL/page_36_picture_1.jpg)

<u>Failure in learning.</u>
*   Training algo may not find solution parameters.
*   Training algo may choose wrong function due to overfitting.

<u>CNN</u>
*   Captures spatial features from an image.
*   Spatial features help identify the object and it's location more accurately.

<u>RNN</u>
*   intermediate results are fed back to predict the outcome of the layer.
*   Information from previous time-step is remembered by a memory function.

<u>Gradient based learning.</u>
*   optimization algorithm uses gradients to update model parameters during training
*   Enables learn complex representations of data.
*   Gradient info/Sensitivity info is needed to determine the search directions.
*   Spatial and temporal partial derivatives are used to estimate flow at every position.


![Figure on page 37](images/NNDL/page_37_picture_1.jpg)

Types:-
*   Batch gradient descent
*   (ii) Stochastic gradient descent
*   (iii) mini batch gradient descent.

<u>## Back propagation.</u>
*   Information flows backward to compute gradient.
*   Cost flows backward, to help calculate gradient.

<u>## Computation graph</u>
*   each node indicates a variable.
*   Composing operations produces complex functions.
*   Backprop as a computation graph:-

```mermaid
graph BT
    w((w)) -- f --> x((x))
    x -- f --> y((y))
    y -- f --> z((z))

    y -- "f'" --> dzdy((dz/dy))
    x -- "f'" --> dydx((dy/dx))
    w -- "f'" --> dxdw((dx/dw))

    dzdy -- x --> dzdx((dz/dx))
    dydx --> dzdx
    dzdx -- x --> dzdw((dz/dw))
    dxdw --> dzdw
```

```description
A handwritten diagram illustrating the chain rule of calculus within a computation graph. It shows variables w, x, y, and z connected by functions f in a forward pass (upward arrows). Horizontal arrows labeled f' point to derivative nodes (dz/dy, dy/dx, dx/dw). These derivatives are then combined using multiplication (indicated by 'x' symbols) to compute dz/dx and dz/dw, following the chain rule. A box to the right contains the text "Chain rule of calculus".
```


![Figure on page 38](images/NNDL/page_38_picture_1.jpg)

# <u>Gradient- Descent Strategies</u>

$\rightarrow$ Iterative optimization algorithm to find minimum (maximum) of a function.

$\rightarrow$ The function in question is a loss function

$\rightarrow$ It measures the rate of change of output with respect to change in input.

$\rightarrow$ Gradient is a derivative of a function with more than one variable.

## 3 Strategies:

![Figure on page 39 under '3 Strategies:'](images/NNDL/page_39_picture_1.jpg)

(i) **Batch Gradient Descent**: Entire training dataset is used in each iteration to calculate gradient and update model parameters.
takes lot of time.

(ii) **Stochastic gradient descent**: A single randomly chosen training example is used to compute the gradient and update parameters. Updates can be noisy and may lead to oscillations.

(iii) **Mini-batch gradient descent**: Divides the training dataset into manageable groups and updates each separately.

<u>Stochastic gradient descent.</u>

$$\theta(t+1) = \theta(t) - \eta \nabla L (\theta(t), x\_i, y\_i)$$

**Advantages:**
i) Fast convergence.
ii) Memory efficiency.
iii) On-line learning.
iv) Regularization is possible.

**Disadvantages:**
i) Noisy updates (oscillations).
ii) Slow convergence in certain cases.
iii) Hyperparameter sensitivity.
iv) Bias in parameter update.

<mark>Variations of SGD:</mark>

i) SGD with momentum:
$$v(t+1) = \beta v(t) + (1-\beta) \nabla L (\theta(t), x\_i, y\_i)$$
$$\theta(t+1) = \theta(t) - \eta v(t+1)$$

ii) Nesterov Accelerated Gradient:
$$v(t+1) = \beta v(t) + (1-\beta) \nabla L (\theta(t) - \beta v(t), x\_i, y\_i)$$

iii) AdaGrad:
$$G(t) = G(t) + \nabla L (\theta(t), x\_i, y\_i)^2$$
$$\theta(t+1) = \theta(t) - \left( \frac{\eta}{\sqrt{G(t) + \epsilon}} \right) \nabla L (\theta(t), x\_i, y\_i)$$


![Figure on page 40](images/NNDL/page_40_picture_1.jpg)

(iv) RMSProp: $$ G(t+1) = \beta G(t) + (1 - \beta) \nabla L(\theta(t), x_i, y_i)^2 $$
$$ \theta(t+1) = \theta(t) - \left( \frac{\eta}{\sqrt{G(t+1) + \epsilon}} \right) \nabla L(\theta(t), x_i, y_i) $$

(v) Adam: $$ m(t+1) = \beta_1 m(t) + (1 - \beta_1) \nabla L(\theta(t), x_i, y_i) $$
$$ v(t+1) = \beta_2 v(t) + (1 - \beta_2) \nabla L(\theta(t), x_i, y_i)^2 $$
$$ \theta(t+1) = \theta(t) - \left( \frac{\eta}{\sqrt{v(t+1) + \epsilon}} \right) m(t+1) $$

<u>**Backpropagation Learning**</u>
* Supervised learning algorithm for training MLP.
* looks for minimum value of error function using 'gradient descent' technique.

<mark>**Representation Learning.**</mark>
* Algos extract meaningful patterns from raw data to create representations that are easy to understand and process.
* Applications (i) interpretation
    - (ii) Reveal hidden features.
    - (iii) Transfer Learning.
* Features are extracted from unlabelled data by training NN on a secondary supervised learning task.


![Figure on page 41](images/NNDL/page_41_picture_1.jpg)

<u>**Width of a Neural Network**</u>

$\rightarrow$ No. of Neurons / Units in each layer of a NN.
$\rightarrow$ more width $\Rightarrow$ more capacity to capture complex patterns.
$\rightarrow$ more width $\Rightarrow$ better for memorizing and fitting complex data.
$\rightarrow$ But, more width may lead to overfitting.

<u>**Depth of a Neural Network**</u>

$\rightarrow$ No. of layers in a NN.
$\rightarrow$ More depth $\Rightarrow$ better at hierarchial data.
$\rightarrow$ more depth $\Rightarrow$ better at abstract features.
$\rightarrow$ May face vanishing and exploding gradients problems.

<u>**Activation Functions**</u>

$\rightarrow$ Introduce non-linear properties in a Neural Network.

<u>**Restricted Boltzmann Machines**</u>

$\rightarrow$ Used for generative modelling and unsupervised learning.
$\rightarrow$ Stochastic learning processes.
$\rightarrow$ Statistical in nature.
$\rightarrow$ Used in supervised learning.
$\rightarrow$ The state of each individual neuron is taken into account.
$\rightarrow$ They have fixed weights.
$\rightarrow$ However, the weights are to be set.
$\rightarrow$ Its objective is to maximize the consensus function.


![Figure on page 42](images/NNDL/page_42_picture_1.jpg)

$\rightarrow$ It contains two layers of Neurons: (i) Hidden layer
(ii) Visible layer.

$\rightarrow$ Visible layer represents input data.
$\rightarrow$ Hidden layer represents set of features learned by the network.
$\rightarrow$ Connections between neurons in the same layer is not allowed.
$\rightarrow$ RBM learns a compressed representation of input data by reducing input dimensionality.
$\rightarrow$ There is no output layer.
$\rightarrow$ It uses a collaborative filtering technique.
$\rightarrow$ Probabilistic model used for unsupervised learning.

Diagram showing a Visible layer with four circular nodes and a Hidden layer with four circular nodes. Text to the right states: "every node in visible layer is connected to every node in Hidden layer."

**Restricted means** $\rightarrow$ Visible layer node is not connected to a visible layer node.
Hidden layer node is not connected to a hidden layer node.

Weights represent the probability of being active.


![Figure on page 43](images/NNDL/page_43_picture_1.jpg)

<u>Artificial Neurons</u>

Introduced by McCulloch and Pitts.

$\rightarrow$ one or more binary inputs, 1 one binary output.

$\rightarrow$ They can be combined to have more complex functionalities.

<u>The Perceptron</u>

$\rightarrow$ Made up of Threshold Logic Units (TLUs).

$\rightarrow$ Each input connection of a TLU is associated with a weight.

$\rightarrow$ The TLU first computes a linear function of its inputs and applies a step function to it.

$\rightarrow$ A perceptron is composed of one or more TLUs organized in a single layer, every TLU is connected to every input.

$\rightarrow$ Perceptron is trained according to the Hebbs rule.

$\rightarrow$ The decision boundary of each TLU is linear, so perceptrons are incapable of learning complex patterns.

$\rightarrow$ By stacking multiple perceptrons this limitation can be overcome.


![Figure on page 44](images/NNDL/page_44_picture_1.jpg)

<u>MLP</u>
* Contains one i/p layer, one or more hidden layers and one output layer.
* An ANN having a deep stack of hidden layers is called a deep Neural Network (DNN).
* The connection weights should be initialized randomly, else the symmetry problem won't break.


![Table on page 45](images/NNDL/page_45_table_1.jpg)

# <u>Training Deep Neural Networks</u>

## <u>Vanishing / Exploding gradients problem</u>

![Table on page 46 under '<u>Vanishing / Exploding gradients problem</u>'](images/NNDL/page_46_table_1.jpg)

$\rightarrow$ Often, gradients get smaller and smaller as gradient descent algorithm progresses to lower layers.

$\rightarrow$ So, the gradient descent update leaves the lower layers virtually unchanged and training never converges to a good solution.

$\rightarrow$ Sometimes, gradients grow bigger and bigger until layers get very big descent updates and the algorithm diverges (common in RNN)

$\rightarrow$ This is called the unstable gradients problem where different layers learn at different speeds.

Cause: Sigmoid activation and weight initialization increase the variance of outputs more.

# <u>Better Activation Functions:-</u>

ReLU suffers from 'dying ReLU' problem, which means neurons output just '0'.

This problem happens when there is a large learning rate. A neuron dies when weights are tweaked in such a way that the input of ReLU is negative.

## Leaky ReLU

$f(z) = \max(\alpha z, z)$

$\alpha$ is a hyperparameter, and defines how much the function leaks.

* Ensures that neurons never die, and can go into a long coma.
* Always outperforms strict ReLU.

## RReLU:-

* Randomized Leaky ReLU.
* $\alpha$ is picked randomly in a given range and fixed to an average value during training.

## PReLU (Pa

* Parametric Leaky ReLU.
* $\alpha$ is learned as a free parameter instead of as a hyperparameter.

## Disadvantages:-

![Figure on page 47 under 'Disadvantages:-'](images/NNDL/page_47_picture_1.jpg)

* Not smooth, this makes GD bounce about the optimum and slow down convergence.

Smooth variants of ReLU
(i) ELU
(ii) SELU

<u>Exponential Linear Unit</u>
-> Reduced training time.
-> Better than other relu.
-> $ELU_{\alpha}(z) = \begin{cases} \alpha(e^z - 1), & z < 0 \\ z, & z \geq 0 \end{cases}$
-> Overcomes the vanishing gradients problem.
-> avg output will be closer to '0' because of negative values.
-> $\alpha = 1 \Rightarrow$ smooth everywhere.
-> Slower to compute than regular ReLU.

<u>Scaled ELU</u>
-> Scaled variant of ELU.
-> SELU = 1.05 ELU (1.67).
-> If all hidden layers use SELU, the network will self-normalize.
-> Normalize $\Rightarrow$ mean = 0, $\sigma = 1$
-> This solves the unstable gradients problem.


![Figure on page 48](images/NNDL/page_48_picture_1.jpg)

<u>Unsupervised Training</u>

* When there is a complex task with not much labelled data.
* Less expensive.
* Can be used for a GAN or a autoencoder.
* And then the lower layers of this model can be reused, adding a output layer and fine tuning it to the task using supervised learning.
* Earlier RBMs were used. Now, GANs or Autoencoders are used.
* But nowadays training is done in one shot.

<u>Faster Optimizers:</u>

## Momentum

![Figure on page 49 under 'Momentum'](images/NNDL/page_49_picture_1.jpg)

* Regular gradient descent doesn't pickup speed.
* In momentum concept, gradient is used as an acceleration to stimulate a friction mechanism, a hyper parameter $\beta$ (momentum) is introduced.
* Escapes plateaus faster.

<u>Nesterov Accelerated Gradient</u>

* Measures gradient of cost function not at local position but slightly ahead in the direction of momentum.
* This update ends up closer to optimum as is significantly faster.

<u>Adagrad</u>

$\rightarrow$ achieves a correction in direction earlier by scaling down gradient vector along the correct direction.
$\rightarrow$ It decays the learning rate.
$\rightarrow$ faster decay for steeper dimensions than with gentler slopes (adaptive).
$\rightarrow$ Requires much less tuning of $\eta$.
$\rightarrow$ stops too early as the learning rate decays, and may never converge to global optimum.

<u>RMS Prop</u>

fixes adagrad by accumulating gradients from the recent iterations only.


![Table on page 50](images/NNDL/page_50_table_1.jpg)

# <u>Auto Encoders</u>

* ANNs capable of dense representations of input data.
* These dense representations are called 'latent representations' or 'codings'.
* It works unsupervised, learn to copy inputs to outputs.
* Codings typically have a lower dimensionality than the input.
* They also act as feature detectors.
* Can be used for unsupervised pretraining of neural networks.
* Some autoencoders are generative models.
* These are capable of generating random new data that looks very similar to the training data.
* Noise can be added or size of latent representations can be limited.
* This forces the model to learn efficient ways of representing the data.
* It always has two parts: (i) Encoder (recognition network)
(ii) Decoder (generation network).
* No. of neurons in o/p layer = No. of neurons in input layers.
* The outputs are called reconstructions.
* Cost function contains a reconstruction loss.
* Because the internal representation of the autoencoder has lower dimensionality than input data, the auto encoder is said to be 'undercomplete'.


![Figure on page 51](images/NNDL/page_51_picture_1.jpg)

$\rightarrow$ Because of this, it cannot just copy inputs to outputs.
$\rightarrow$ It is forced to learn the most important features in input data and drops the unimportant ones.

$\rightarrow$ Applications: PCA with linear autoencoders
Unsupervised pretraining using stacked autoencoders.

<u>Variations:</u>

(i) Sparse Autoencoder: By reducing the number of active neurons in the coding layer, it is forced to represent the most important feature.

(ii) Variational Autoencoder: probabilistic, generative autoencoders similar to RBM, but easier to train, and faster sampling.
perform variational Bayesian inference.

(iii) Convolutional Autoencoders: Reduces dimensionality while increasing feature maps, and upscales the image reducing it back to original dimensions.

(iv) Denoising autoencoders: Adding noise to inputs and learning to recover original inputs makes the model learn useful features.
Noise: (i) Gaussian noise
(ii) Dropout.
A dropout layer is added to the encoders.


![Figure on page 52](images/NNDL/page_52_picture_1.jpg)

<u>Generative Adversarial Networks</u>

*   NNs capable of generating data.
*   Applications:
    *   (i) Superresolution
    *   (ii) Colorization
    *   (iii) Image editing.
    *   (iv) Predicting next frames in a video.
    *   (v) Dataset augmentation.
    *   (vi) Identifying weaknesses in other models.

*   Composed of two Neural Networks:
    *   (i) Generator: tries to generate data similar to input data.
    *   (ii) Discriminator: tries to tell real data from fake data.

*   Generator and discriminator compete with each other during training.

<u>Generator</u>
*   Takes a random distribution (Gaussian typically) as input.
*   Similar to decoder in a variational autoencoder.

<u>Discriminator</u>
*   Takes either a fake image from the generator or a real image from the training set and guesses whether input is fake or real.


![Figure on page 53](images/NNDL/page_53_picture_1.jpg)

* Because a GAN is composed of two networks with different objectives, it cannot be trained like a regular network.
* Each training iteration has two phases.
    <u>Phase 1</u>: Train the discriminator.
    A batch of real images is sampled from the training set and completed with an equal number of fake images produced by the generator. (labelling is done).
    Backprop optimizes only the discriminator in this phase.

    <u>Phase 2</u>: Train the generator.
    Produce a batch of fake images and feed the discriminator. Backprop optimizes only the generator weights.
    The generator never sees any real images.
    It only learns from the gradients flowing back from the discriminator.

<u>Difficulties</u>: (i) As the training advances, the system reaches Nash equilibrium.
(ii) Mode collapse: Generator's outputs become less diverse.
(iii) Unstable updates.
(iv) Highly sensitive to hyperparameters.


![Table on page 54](images/NNDL/page_54_table_1.jpg)

Solutions: Experience replay solves mode collapse.
minibatch discrimination measures lack of
diversity and provides a statistic that
penalizes lack of diversity.


![Table on page 55](images/NNDL/page_55_table_1.jpg)

<u>CNNS</u>

* emerged from the study of Brains visual cortex.
* Each neuron in convolution layer is connected to pixels in its receptive fields.
* This allows network to concentrate on low-level features in the initial layers and assemble them into high-level features in the next layers in a hierarchial fashion.
* A neuron in $(i, j)$ of a row is connected to the pixels in $(i \text{ to } i + f_h - 1, j \text{ to } j + f_w - 1)$, $f_h$ and $f_w$ are height and width of the receptive field respectively.
* In order to have same height and width as the previous layer, zeros are added around the inputs.
* The horizontal or vertical step size from one receptive field to the other is called the 'Stride'.
* Thus, $(i, j)$ is connected to $(i \times s_h \text{ to } i \times s_h + f_h - 1, j \times s_w \text{ to } j \times s_w + f_w - 1)$ neurons.
* Having a stride $> 1$ helps reduce dimensionality.
* Each neurons weights can be represented as a small image the size of the receptive field.


![Figure on page 56](images/NNDL/page_56_picture_1.jpg)

-> Thus, a full layer of neurons using the same filter outputs a feature map.

-> A feature map highlights the areas in an image that activate the filter most.

-> During training the Convolution layer will automatically learn the most useful filters for its task, and the layers above it will learn to combine them into complex patterns.

-> Each convolution layer has multiple filters and outputs one feature map for each filter.

-> It has one neuron per pixel in feature map.

-> All neurons of a given feature map share the same parameters.

-> Thus, a convolutional layer applies multiple trainable filters to its inputs making it capable of detecting multiple features anywhere in its inputs.

-> Valid Padding: No zero padding. Each neuron's receptive field lies strictly within valid positions inside the input.

-> Same padding: Inputs are padded with enough zeroes on all sides to ensure that output feature maps end up with the same size as the inputs.

-> If stride > 1, then output size will not be equal to input size even for same padding.


![Figure on page 57](images/NNDL/page_57_picture_1.jpg)

<u>Output size:-</u>

i) Valid Padding:-
$$ O_w = \frac{(i_h - f_h + S_h)}{S_h} $$
$$ O_h = \frac{(i_w - f_w + S_w)}{S_w} $$

ii) Same Padding.
$$ O_w = \left( \frac{i_h}{S_h} \right) int. \left[ (O_w - 1) \times S_h + f_h - i_h \right] $$
zeroes are padded.

$$ O_h = \left( \frac{i_w}{S_w} \right) int \left[ (O_h - 1) S_w + f_w - i_w \right] $$
zeroes are padded.

* Each Convolution layer holds layer weights for kernels and biases.

<u>Challenges:-</u> Many hyper parameters.
RAM requirements for back prop.
(No need during inference, but needed during training)
Huge number of parameters may lead to overfitting


![Figure on page 58](images/NNDL/page_58_picture_1.jpg)

# Pooling Layer.

* They subsample the input image in order to reduce the computational load, memory usage and parameters.
* Pooling neuron has no weights.
* It only aggregates the inputs using an aggregate function.
* Max pooling layers offer some translational, scale and rotational invariance.
* But, it is not good as it collapses information and also introduces invariance where it is not needed.
  ex:- semantic segmentation needs equivariance, not invariance.

Some popular CNN architectures: (i) LeNet-5
(ii) AlexNet
(iii) GoogleNet,
(iv) VGGNET
(v) ResNet
(vi) Xception
(vii) SENet
(viii) ResNeXt
(ix) DenseNet.
(x) MobileNet.
(xi) CSPNet.
(xii) EfficientNet.

<u>Object detection:</u>

Classifying and localizing multiple objects in an image


![Table on page 60](images/NNDL/page_60_table_1.jpg)

# <u>RNNS</u>

-> RNNS can predict the future upto a point by analyzing time series data.

-> Once an RNN learns past patterns of data, it is able to use its knowledge to forecast the future.

-> RNNS can work on sequences of arbitrary lengths.

-> difficulties with RNN:-
(i) Unstable gradients (solved by recurrent dropout and recurrent layer normalization).
(ii) Very limited short-term memory (solved with LSTM and GRU).

-> It works the same as a feed forward Network except it has connections pointing backward too.

-> Each Neuron receives: (i) input for current time step
(ii) o/p of previous time step.

-> A layer of recurrent neurons receives: (i) input vector of current time step
(ii) o/p vector of previous time step.

-> Each recurrent neuron has two sets of weights, one for inputs and another for outputs of previous time step.


![Figure on page 61](images/NNDL/page_61_picture_1.jpg)

<u>Memory cells</u>

*   The part of neural network that preserves state across time steps is called memory cell.
*   A single recurrent neuron is capable of learning only short patterns (typically 10 steps).
*   A cells state at each time step, $$h_{(t)} = f(x_{(t)}, h_{(t-1)})$$

<u>Types of RNNs</u>:-

(i) sequence-to-sequence:- Takes a sequence of inputs and gives a sequence of outputs.
(ii) sequence-to-vector:- Takes a sequence of inputs and gives a vector corresponding to the last input in the sequence.
(iii) vector-to-sequence:- (obvious)
(iv) encoder-decoder:- (sequence to vector) + (vector-sequence).

Training RNNs uses a technique called Backpropagation through time (BPTT).


![Figure on page 62](images/NNDL/page_62_picture_1.jpg)

\* To train an RNN on long sequences, it should run over many time steps.
\* This makes an unrolled RNN a very deep network.
\* This deep network may suffer from unstable gradients problem. (solved with normalization)
\* Also, when trained on long sequences, it will gradually forget the first inputs. (solved with LSTM cells and GRU cells)

<u>LSTM cells</u>
\* converges faster and detects longer-term patterns in data.
\* Its state has two vectors: $h_t$, $c_t$
    * $h_t$ $\rightarrow$ short-term state
    * $c_t$ $\rightarrow$ long-term state
\* The network learns what to store in long term state and what to forget.
\* Current input $x_{(t)}$ and short term state $h_{(t-1)}$ are fed to four fully connected layers:
    (i) Outputs $g_{(t)}$.
    (ii) Outputs $f_{(t)}$: Controls forget gate, which part of long term state should be erased.
    (iii) Outputs $i_{(t)}$: Controls input gate, which tells what parts of $g_{(t)}$ should be added to long-term state.


![Figure on page 63](images/NNDL/page_63_picture_1.jpg)

(iv) Outputs $o(t)$: Controls output gate, which decides what parts of long-term state should be read and output at this time step to $h(t)$ and $y(t)$.

So, LSTM cell can:
(i) learn to recognize an important input.
(ii) store that important input in long-term state.
(iii) preserve it for as long as needed.

<u>**GRU cells:-**</u>
-> A simplified version of LSTM cell.

**Simplifications:-**
* Both state vectors are merged into $h(t)$.
* A single gate controller controls forget and input gates. When one opens, the other closes.
* No o/p gate. Full state vector is outputted at every time step.
* New gate controller $r(t)$ which tells what part of previous state will be shown to $g(t)$.

However good LSTMs and ~~R~~GRU cells are, they still can't tackle very long sequences. So, input sequences are shortened using 1D Convolution layers.


![Figure on page 64](images/NNDL/page_64_picture_1.jpg)