# COURSE 1

<u>What is Machine learning?</u>
Definition: Field of study that gives computer the ability to learn without being explicitly programmed. [Checkers example]

Major 2+1 types of learning:
1. Supervised
2. Unsupervised
3. Reinforcement

<u>Supervised Learning part 1</u>
The key characteristic of supervised learning is that you give your learning algorithms examples to learn from.

It learns $x$ to $y$ or input $\rightarrow$ output mapping.
The correct pairs of $x$ and $y$ are given and learning algorithm eventually learns to take just the I/P without O/P label and gives reasonably accurate prediction / guess of O/P.

$$X \longrightarrow Y$$
I/P O/P label

Learns from being given
"right answers"

Scanned with CamScanner

Escamples:
Email $\rightarrow$ spam (0/1) - spam filter
audio $\rightarrow$ text trans - speech rec
English $\rightarrow$ spanish - m/c transl
ad, user info $\rightarrow$ click? (0/1) - OIL adv
image, radar info $\rightarrow$ posit<sup>n</sup> of car - self driving
image of phone $\rightarrow$ defect (0/1)? - visual inspec

Supervised learning part 2

| Regression                   | Classification    |
| ---------------------------- | ----------------- |
| Predict a number from        | Predict category  |
| infinitely many possible O/P | from small number |
|                              | of possible O/P   |


Unsupervised learning part 1
Find something interesting in unlabeled data
(given I/P x and O/P y, find structure in data)

Part 2
Unsupervised learning

| Clustering           | Dimentionality Red  |
| -------------------- | ------------------- |
| group similar points | compress data using |
| together             | fewer numbers       |


Anamoly det
Find unusual
data points

Scanned with CamScanner

![table — page 2](images/ML Notes/img_p1_1.jpg)

Supervised Machine Learning (Andrew NG) notes by URVI JAIN

<u>Linear Regression Model</u>
<u>Linear Regression with one Variable</u>
<u>Terminology:</u>

* **Training set:** Data used to train the model
* **x** = "input" variable, I/P features, features
* **y** = "O/P" " , target variables
* **m** = number of training example (size of DS / rows in DS)
* **(x, y)** = individual training example
* **(x<sup>(i)</sup>, y<sup>(i)</sup>)** = i<sup>th</sup> training example
    * (1<sup>st</sup>, 2<sup>nd</sup> ... i - specific row)
    * $\neq x^i$ (exponent)

**Training set:**

|     | x             | y               |              |           |
| --- | ------------- | --------------- | ------------ | --------- |
|     | size in feet² | price ($1000's) |              |           |
| 1)  | 2104          | 400             |              |           |
| 2)  | 1416          | 232             | m =          | 47        |
|     | 1534          | 315             | x(1) =       | 2104      |
|     |               |                 | y(1) =       | 400       |
|     |               |                 | x(1), y(1) = | 2104, 400 |
| 47) | 3210          | 870             |              |           |


Scanned with CamScanner

![table — page 3](images/ML Notes/img_p2_1.jpg)

Linear Reg (P2)

```mermaid
graph TD
    A[training set] -- fed to --> B[learning algorithm]
    B -- produce --> C{f}
    X((X)) -- (I/P) --> C
    C -- (O/P) --> Y((ŷ))
    
    subgraph Labels
    direction LR
    L1[features I/P]
    L2[targets O/P]
    end
    A --- L1
    A --- L2
```

(hypothesis)
OR
(function)

```mermaid
graph LR
    X[X] -- I/P feature --> F((f))
    F -- model --> Y[ŷ]
    Y -- O/P - predict --> E[estimated / predicted value]
    E -- (estimated y) --> T[actual target value]
```

How to represent $f$?

If we assume (for now) that $f$ is a straight line:
$$ \hat{y} = f(x) $$
$$ f_{w,b}(x) = wx + b $$

$w$ and $b$ are numbers and predicted $\hat{y}$ will depend on $x$ (I/P feature)

$f_{w,b}(x) = f$ is a $f(n)$, which takes $x$ and depending of $w$ & $b$ it gives $\hat{y}$.

Scanned with CamScanner

![diagram or flowchart — page 4](images/ML Notes/img_p3_1.jpg)

A hand-drawn graph showing a linear regression line through several data points marked with 'x' on a Cartesian coordinate system with axes labeled y and x. The equations $f_{w,b}(x) = wx + b$ and $f(x) = wx + b$ are written next to the graph.

This is a linear line : linear regression with one variable / Univariate linear reg.
$\hookrightarrow$ (Single feature $x$)

\- - - - - LAB - - - - -

<u>Cost Function</u>
Cost fcn tells us how well a model is doing
So that we can try to make it better

Training set

| size in feet² (x)<br/>features | price $1000's<br/>target |
| ------------------------------ | ------------------------ |
| 2104                           | 460                      |
| 1416                           | 232                      |
| .                              | .                        |
| .                              | .                        |


Model: $f_{w,b}(x) = wx + b$

$w, b =$ parameters

Scanned with CamScanner

![table — page 5](images/ML Notes/img_p4_1.jpg)

Parameters: Variables you adjust during training to improve the model. They are also known as co-efficients / weights.

| Chart 1                  | Chart 2                            | Chart 3                               |
| ------------------------ | ---------------------------------- | ------------------------------------- |
| Horizontal line at y=2.5 | Line through origin with slope 0.5 | Line with y-intercept 1 and slope 0.5 |
| $f(x) = 0 \cdot x + 2.5$ | $f(x) = 0.5 \cdot x + 0$           | $f(x) = 0.5 \cdot x + 1$              |
| $\hat{y} = 2.5$          |                                    |                                       |
| $w = 0$                  | $w = 0.5$                          | $w = 0.5$                             |
| $b = 2.5$                | $b = 0$                            | $b = 1$                               |


Linear Regression: - choose values of params $w$ and $b$ such that straight line you get for $f(x)$ somehow fits the data <mark>well</mark>
passing roughly / somewhere close to almost all train<sup>g</sup> ex

Scatter plot with data points (x) and a linear regression line f(x). It shows the relationship between a specific input x^(i), the actual output y^(i), and the predicted output y-hat^(i).

$$\hat{y}^{(i)} = f_{w,b}(x^{(i)})$$

$$f_{w,b}(x^{(i)}) = wx^{(i)} + b$$

Scanned with CamScanner

![table — page 6](images/ML Notes/img_p5_1.jpg)

Que: How do you chose values of $w$ and $b$ such that value of $\hat{y}^{(i)}$ is close to $y^{(i)}$
(predicted) (target)

For this, we will see how well a line fits training data. This is measured by cost fcn

## Cost Function
### Squared Error Cost Function
$$J(w,b) = \frac{1}{2m} \sum_{i=1}^{m} (\hat{y}^{(i)} - y^{(i)})^2$$

*   $m$: # of traing ex
*   $(\hat{y}^{(i)} - y^{(i)})$: error
*   $^2$: sq of error terms
*   $2m$: averge calc because we will have large DS

Since $\hat{y}$ is predicted value, we can rewrite as
$$J(w,b) = \frac{1}{2m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)})^2$$

## Cost function intuition
**Recap:**
**Model** $f_{w,b}(x) = wx + b$
**Parameters** $w, b$
**Cost f(n)** $J(w,b) = \frac{1}{2m} \sum_{i=1}^{m} (\hat{y}^{(i)} - y^{(i)})^2$
(predicted) (target)
**Goal** $\underset{w,b}{\text{minimize }} J(w,b)$

Scanned with CamScanner

Simplified Version:
lets assume that $b = 0$ in our $eq^n$

$f_w(x) = wx$ $b = 0$

($b = 0$ $\therefore$ line pass through origin) graph showing a line through the origin

$$J(w) = \frac{1}{2m} \sum_{i=1}^{m} (f_w(x^{(i)}) - y^{(i)})^2$$
$\uparrow$ $wx^{(i)}$ (since $b = 0$)

Visualization:
lets suppose we have points as
(1,1) , (2,2) , (3,3) ...
we start by keeping $w = 0, 0.5, -1, 1$ ...
and plot graph b/w $w$ and $J(w)$
for cost:

| w    | J(w) |
| ---- | ---- |
| -0.5 | 1.2  |
| 0    | 0.5  |
| 0.5  | 0.2  |
| 1    | 0    |
| 1.5  | 0.2  |
| 2    | 1.1  |


Goal of linear regression:- $\underset{w,b}{\text{Minimize }} J(w,b)$

Scanned with CamScanner

![table — page 8](images/ML Notes/img_p7_1.jpg)

# Gradient Descent

$$ w = w - \alpha \left[ \frac{\partial}{\partial w} J(w, b) \right]^\star $$

Where
$\alpha$ = learning rate
It controls how big step do we take. If $\alpha$ is large, this means GD is aggressive and we take huge steps & $\alpha$ is too small means very small steps.

$\star$ = Derivative term of cost f(n) J. It tells us about direct<sup>n</sup> of learning step.

$\alpha$ and $\star$ together tells about size of steps

$$ b = b - \alpha \frac{\partial}{\partial b} J(w, b) $$

**Correct: Simultaneous update of parameters**

$$ tmp\_w = w - \alpha \frac{\partial}{\partial w} J(w, b) $$
$$ tmp\_b = b - \alpha \frac{\partial}{\partial b} J(w, b) $$

$w = tempw$
$b = tempb$

Scanned with CamScanner

Intuition :-

Repeat until convergence {

$$ w = w - \alpha \frac{\partial}{\partial w} J(w,b) $$

$$ b = b - \alpha \frac{\partial}{\partial b} J(w,b) $$

}

A graph of a convex function J(w) against w. Two points are marked on the curve with tangent lines. An arrow points from the right-side tangent line to the text "slope = ∂/∂w J(w)". Arrows on the w-axis indicate movement towards the minimum from both sides.

Learning rate is always +ve no.
So, if slope is +, we decrease w and move left. If slope is negative, we move rt.

If $\alpha$ is :
1. **too small**
   $\rightarrow$ GD will be very slow
2. **too large**
   $\rightarrow$ may fail to converge
   $\rightarrow$ overshoot & never reach min

Scanned with CamScanner

![graph or figure — page 10](images/ML Notes/img_p9_1.jpg)

In case of 2 minimas (more than 1)

A hand-drawn graph showing a cost function J(w) with two local minima. A red dot marks a local minimum where the slope is zero. An arrow points from this point to the equation w = w - alpha(0).

local minimum (slope = 0)
$\rightarrow w = w - \alpha(0)$
$\therefore w = w$

As we approach minima, slope $\downarrow$ & derivative becomes $\downarrow$

Near local minima
- Derivative gets smaller
- update steps become smaller

$\Rightarrow$ At local minima GD leave value of w unchanged
Then further GD steps do nothing

Scanned with CamScanner

![graph or figure — page 11](images/ML Notes/img_p10_1.jpg)

<mark>Gradient Descent for Linear Algo:</mark>

Linear Regression Model

$$ f_{w,b}(x) = wx + b $$

Cost function

$$ J(w,b) = \frac{1}{2m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)})^2 $$

Gradient descent algorithm

repeat until convergence

{
$$ w = w - \alpha \frac{\partial}{\partial w} J(w,b) $$
$$ \longrightarrow \frac{1}{m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)}) x^{(i)} $$

$$ b = b - \alpha \frac{\partial}{\partial b} J(w,b) $$
$$ \longrightarrow \frac{1}{m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)}) $$
}

Scanned with CamScanner

Optional [Math Derivation]

$$ \frac{\partial}{\partial w} J(w, b) = \frac{\partial}{\partial w} \frac{1}{2m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)})^2 $$

$$ = \frac{\partial}{\partial w} \frac{1}{2m} \sum_{i=1}^{m} (wx^{(i)} + b - y^{(i)})^2 $$

$$ \text{derivative of } = \frac{2}{2m} \sum_{i=1}^{m} (wx^{(i)} + b - y^{(i)}) \cdot x^{(i)} $$
$\frac{d}{dw} (wx + a)^2 = 2(wx + a) \cdot x$

$$ = \frac{1}{m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)}) x^{(i)} $$

Similarly, we get for $\frac{\partial}{\partial b} J(w, b)$
and put them in GD algo

Repeat until convergence {

$$ w = w - \alpha \frac{1}{m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)}) x^{(i)} $$

$$ b = b - \alpha \frac{1}{m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)}) $$

}

with <mark>simultaneous update of $w$ and $b$</mark>

Scanned with CamScanner

A hand-drawn red parabola opening upwards. This type of curve is known as convex f(n), which have only one global min & we always converge to it.

(optional)
\-\- LAB WORK VDO \-\-

<mark>WEEK 2</mark> Multiple Variables
Linear Regr with multiple variables

| Price (1000's $) | Size in feet² | # bedrooms | # floors | Age of home |
| ---------------- | ------------- | ---------- | -------- | ----------- |
| y                | X₁            | X₂         | X₃       | X₄          |
|                  | ①             | ②          | ③        | ④           |


$X_j = j^{th}$ feature
$n = \text{total no. of features (here 4)}$
row vector $\leftarrow \vec{x}^{(i)} = \text{features of } i^{th} \text{ training example.}$

$x_j^{(i)} = \text{value of feature } j \text{ in } i^{th} \text{ example}$
$\hookrightarrow j^{th} \text{ feature of } i^{th} \text{ sample}$

Previously: $f_{w,b}(x) = wx + b$

now, since we have multiple features:
$f_{w,b}(x) = w_1x_1 + w_2x_2 + \dots w_nx_n + b$

eg:
$$ \overset{\text{size}}{\nearrow} 0.1x_1 + \overset{\text{# bedrooms}}{\nearrow} 4x_2 + \overset{\text{# floors}}{\nearrow} 10x_3 + \overset{\text{years}}{\nearrow} -2x_4 + \underset{\substack{\uparrow \\ \text{base}}}{\text{80}} $$

if house is 1 yr old, its price = price - 2k

Scanned with CamScanner

![table — page 14](images/ML Notes/img_p13_1.jpg)

$$f_{\vec{w},b}(\vec{x}) = w_1x_1 + w_2x_2 + \dots w_nx_n + b$$

$$\vec{w} = [w_1 \quad w_2 \quad w_3 \quad w_4 \dots]$$
$b$ is a number

vector $\vec{x} = [x_1 \quad x_2 \quad x_3 \dots x_n]$

$$f_{\vec{w},b}(\vec{x}) = \vec{w} \cdot \vec{x} + b$$ (dot product)
$$= w_1x_1 + w_2x_2 + w_3x_3 \dots + w_nx_n + b$$
multiple linear regression
OR
multivariate " "

## Vectorization Part 1

**Parameters and features:** linear algebra = 1-n
python = 0-(n-1)

$$\vec{w} = [w_1 \quad w_2 \quad w_3 \dots]$$

$b$ is a number

$$\vec{x} = [x_1 \quad x_2 \quad x_3 \dots]$$

\* dot product in np: `f = np.dot(w, x)`
`+ b`
<u>Imp</u>

\# Vectorizat<sup>n</sup> makes code shorter

Scanned with CamScanner

<page_number>3</page_number>

# Vectorization part 2

| W/O Vect.                                         | With Vect:   |
| ------------------------------------------------- | ------------ |
| for j in range(0, 16):<br/>f = f + w\[i] \* x\[i] | np.dot(w, x) |


| t₀<br/>t₁      | f + w\[0] \* x\[0]<br/>f + w\[1] \* x\[1] | t₀                 | w\[0]<br/>x\[0]      | w\[1]<br/>x\[1] | ... | w\[15]<br/>x\[15] |
| -------------- | ----------------------------------------- | ------------------ | -------------------- | --------------- | --- | ----------------- |
| t₂             | .                                         | t₁                 | ↙                    |                 |     |                   |
| .              | .                                         |                    | w\[0] \* x\[0] + ... |                 |     |                   |
| t₁₅            | .                                         |                    |                      |                 |     |                   |
| take t₀ to t₁₅ |                                           | takes t₀ & t₁ only |                      |                 |     |                   |


Vectorization enables parallel processing

C1, W2
L02

Gradient Descent for multiple LR:
n features ($n \geq 2$) ($\vec{y} = \vec{w} \cdot \vec{x} + b$)

repeat {
$j=1$ $w_1 = w_1 - \alpha \frac{1}{m} \sum_{i=1}^{m} (f_{\vec{w}, b}(\vec{x}^{(i)}) - y^{(i)}) x_1^{(i)}$ $\rightarrow \frac{\partial}{\partial w_1} J(\vec{w}, b)$

...

$j=n$ $w_n = w_n - \alpha \frac{1}{m} \sum_{i=1}^{m} (f_{\vec{w}, b}(\vec{x}^{(i)}) - y^{(i)}) x_n^{(i)}$

$b = b - \alpha \frac{1}{m} \sum_{i=1}^{m} (f_{\vec{w}, b}(\vec{x}^{(i)}) - y^{(i)})$ }

Simult. update ($w_1, w_2, \dots, w_n$) and $b$

Scanned with CamScanner

![table — page 16](images/ML Notes/img_p15_1.jpg)

Previous notation    Vector notation
 Parameters     W1,…,W               rvector oflengthn
                                     W= [W1 … Wn]
                b                    b still a number
 Model  fw,b(x) = wx1 + … +Wnn + b   fw,b()= wx+b
 Cost function  J(W1,…, Wn,, b)      1(w)b) dot product

 Gradient descent
        repeat{      a               repeat {
             j =  α -J(w1,…, Wn, b)   =  αᵃ JW b)
                     dw                      ∂w
                     J(W1,…,Wn,, b)          aJwb
                                       b = bα
                                             rb
             }                         }
 Stanford ONLINE  Deeplearning.A              Andrew Ne
 40 2:19 / 7:45                                       -

                  Gradient descent
 One feature                   n features (n ≥ 2)
 repeat {  m                   repeat {               m
                  (fw,b(x(i) − y(i)x() j=1    1       (fvw) () x()
 W =w-α                        W1}=W1}-αₘ
           mi=                                :        a (w, b)
a                                                      $r1}$
                  (w, b)       j=n                    m
$a                                                 1 (f w,b(x(i) − (i)()
                               Wn = W − αm ∑

           1 m                 b = b-α 1 m(,b((i) − ()
 b= b-α         (fw,b(x(i) − (i)                   m
           m                                       i=1
           =1                                 simultaneously update
 simultaneously update w, b                   j(for= 1,…,n) and b
 }
 Stanford oNLINE  DeepLearning.AI                                  Andrew Ng

<page_number>P①</page_number>

Alternative to gradient descent
Normal Equation
→ only for linear regression
→ Solve for $w$ and $b$ w/o iteration

Disad:
→ doesn't solve other (cant generalize)
→ Slow if # features is large (>10,000)

Normal eqn method may be used in ML lib that implement linear regression (in backend)

— LABS — C1W2L2

Feature Scaling Part 1
Practical tips for Linear Regression
small chagn in $w_1$ → large chagn in price (very import)

Print out ← P②

Part 2: Choosing $\alpha$ ①

| iterations | J(w,b) |
| ---------- | ------ |
| 0          | 10     |
| 100        | 2      |
| 200        | 1      |
| 300        | 0.5    |


learning curve
* this point means cost (J) after 100 iterations
* better. {gives adv warning & visualization}

②
**Auto convergence test**
let $\varepsilon$ be $10^{-3}$ (0.001)
If $J(\vec{w},b)$ decreased by $\le \varepsilon$ in one iteration, declare convergence (found $w$ & $b$ close to minima)

Scanned with CamScanner

![table — page 18](images/ML Notes/img_p17_1.jpg)

# Feature and parameter values

$$price = w_1x_1 + w_2x_2 + b$$
$x_1$: size (feet<sup>2</sup>)
range: 300 — 2,000
<mark>large</mark>

$x_2$: # bedrooms
range: 0 — 5
<mark>small</mark>

House: $x_1 = 2000$, $x_2 = 5$, $price = \$500k$ <mark>one training example</mark>

size of the parameters $w_1, w_2$?

| $w\_1 = 50$, $w\_2 = 0.1$, $b = 50$      | $w\_1 = 0.1$, $w\_2 = 50$, $b = 50$   |
| ---------------------------------------- | ------------------------------------- |
|                                          | *small* *large*                       |
| $price = 50 \* 2000 + 0.1 \* 5 + 50$     | $price = 0.1 \* 2000k + 50 \* 5 + 50$ |
| $100,000K$ $0.5K$ $50K$                  | $200K$ $250K$ $50K$                   |
| $price = \\$100,050.5k = \\$100,050,500$ | $price = \\$500k$ *more reasonable*   |


Stanford Online logo DeepLearning.AI logo Andrew Ng
3:14 / 6:34

## Feature size and parameter size

|               | size of feature $x\_j$ | size of parameter $w\_j$ |
| ------------- | ---------------------- | ------------------------ |
| size in feet² | large orange arrow     | small blue arrow         |
| # bedrooms    | small orange arrow     | large blue arrow         |


## Feature size and gradient descent

| Features                                                                                                               | Parameters                                                                                                                     |
| ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Scatterplot of # bedrooms vs size in feet² showing a wide horizontal range (300-2000) and narrow vertical range (0-5). | Contour plot of J(w, b) showing a very tall, narrow elliptical shape with w2 on the y-axis (0-100) and w1 on the x-axis (0-1). |
| Scatterplot of rescaled # bedrooms vs rescaled size in feet² showing both features on a similar scale (0-1).           | Contour plot of J(w, b) showing circular contours when features are rescaled.                                                  |

![table — page 19](images/ML Notes/page_19.jpg)

J(w,b) i.e cost should always decrease in every iteration

## Choosing good learning rate

Problems with GD:

Two line charts showing problematic Gradient Descent behavior. The first shows J oscillating over iterations. The second shows J increasing over iterations with the note "bug in code OR α is ↑ large".

Two charts of J vs parameter w. The first shows overshooting with the note "α is ↑". The second shows convergence with the note "α small".

With smaller enough $\alpha$, $J(\vec{w}, b)$ should $\downarrow$ on every iteration

**Always do:**
Keep $\alpha$ very small & check if $J(\vec{w}, b)$ [cost] is decreasing in every iteration. If not, there's a bug in code.
try: (0.001 0.01 0.1 1)
although these aren't best & may take lots of iteration, but can tell us about buggy code

$\therefore$ For these $\alpha$, run for some iterations and plot learning curve to check for improvement.

--- IMP — LAB — IMP ---
C1W2L3: Feature scaling and learning Rate

Scanned with CamScanner

# Feature Engineering

$$ f_{\vec{w},b} (x) = w_1 x_1 + w_2 x_2 + b $$
<sub>length</sub> <sub>breadth</sub>

Diagram of a house plot with dimensions x₁ (l) and x₂ (b)

$area = l \times b$
$\therefore x_3 = x_1 x_2$ (new feature)
$$ f_{\vec{w},b} (x) = w_1 x_1 + w_2 x_2 + w_3 x_3 + b $$

**Defi:** Using intuition to design new features by transforming or combining original features

# Polynomial Regression

Scatter plot of house size vs price with a fitted curve

$\rightarrow$ we might think quadratic
$w_1 x + w_2 x^2 + b$
but, quadratic goes down
which isn't possible (size of house $\uparrow$ but price $\downarrow$)

\* we might use: $$ f_{\vec{w},b} (x) = w_1 x + w_2 x^2 + w_3 x^3 + b $$

--- LAB ---

--- WEEK 1 DONE ---

Scanned with CamScanner

![graph or figure — page 21](images/ML Notes/img_p20_1.jpg)

<mark>WEEK 3</mark> Classification

| Que                    | Ans (y) | Ans (y) |
| ---------------------- | ------- | ------- |
| Is email spam          | no/0    | yes/1   |
| Is transactn fradulant | no/0    | yes/1   |
| Is tumor malignant     | no/0    | yes/1   |


Here, 'y' can have only 2 values $\begin{cases} \text{yes} \\ \text{no} \end{cases}$ } BINARY CLASSIFICATION
2 possible classes = categories

| False          | True                              |
| -------------- | --------------------------------- |
| 0              | 1                                 |
| negative class | positive class                    |
| $\neq$ bad     | $\neq$ good (but ans to question) |


Logistic Regression
It is a classification algorithm

Sigmoid function

<!-- layout: chart_scratchpad
1. [CHART TYPE] Line chart (Sigmoid function).
2. [AXES & SERIES] X-axis: z (-3 to +3). Y-axis: g(z) (0 to 1). Series: Sigmoid curve.
3. [DIMENSIONS] 2 columns (z, g(z)) x 4 rows (labeled ticks).
4. [PRECISION] Gridless, labeled at 0, 0.5, 1 on Y and -3, 0, 1, +3 on X.
5. [EXCEPTIONS] None.
6. [CAPTION] None.
7. [PROOF ROW] z | g(z); 0 | 0.5.
-->
Sigmoid function graph showing an S-shaped curve crossing the y-axis at 0.5, with horizontal asymptotes at 0 and 1.

sigmoid f(n)
logistic function
o/p b/w 0 and 1

$$ g(z) = \frac{1}{1 + e^{-z}} $$

where
$0 < g(z) < 1$
$e = 2.7$

Scanned with CamScanner

![table — page 22](images/ML Notes/img_p21_1.jpg)

If we take $f_{\vec{w},b}(\vec{x})$

$$z = \vec{w} \cdot \vec{x} + b$$
$\downarrow$
$z$

$$g(z) = \frac{1}{1 + e^{-z}}$$

$\therefore$ for logistic regression

$$g(\underbrace{\vec{w} \cdot \vec{x} + b}_{z}) = \frac{1}{1 + e^{-(\vec{w} \cdot \vec{x} + b)}}$$

Interpretation of logistic regression O/P

= Probability that class is one '1'

Example
$x$ is 'tumor size'
$y$ is 0 (not malignant)
or 1 (malignant)

$f_{\vec{w},b}(\vec{x}) = 0.7 \rightarrow$ this means 70% chance that $y$ is 1 (malig. tumor)

then $f_{\vec{w},b}(\vec{x}) [y=0] = 0.3$
$\hookrightarrow 0.7 + 0.3 = 1$

Scanned with CamScanner

Bayi's theorem

$$ f_{\vec{w},b}(\vec{x}) = P(y=1 \mid \vec{x} ; \vec{w}, b) $$

$\rightarrow$ Probability thgt $y=1$ given I/P $\vec{x}$ and parameters $\vec{w}$ and $b$

<u>Decision Boundary</u>

LR Recap

Sigmoid function graph showing g(z) vs z

$f_{\vec{w},b}(\vec{x}) =$

$$ z = \vec{w} \cdot \vec{x} + b $$
$\downarrow$
$$ g(z) = \frac{1}{1 + e^{-z}} $$

$$ f_{\vec{w},b}(\vec{x}) = g(\vec{w} \cdot x + b) = \frac{1}{1 + e^{-(\vec{w}x + b)}} $$

$$ = P(y=1 \mid \vec{x} ; \vec{w} b) $$

$$ \left. \begin{array}{cc} \diagup & \diagdown \\ 0.7 & 1 - 0.7 \\ & = 0.3 \\ \underbrace{\quad}_{0 \text{ or } 1} & \end{array} \right\} \begin{array}{l} \text{if } f_{\vec{w},b}(\vec{x}) \geq 0.5 \\ \hat{y} = 1 \\ \text{else} \\ \hat{y} = 0 \end{array} $$

Scanned with CamScanner

![graph or figure — page 24](images/ML Notes/img_p23_1.jpg)

Now, when is $f_{\vec{w},b}(\vec{x}) \geq 0.5$

this means when is $g(z) \geq 0.5$
when (by graph)

$$z \geq 0$$
ie $\vec{w}x + b \geq 0$ then $\hat{y} = 1$
if $\vec{w}x + b < 0$ then $\hat{y} = 0$

## Decision boundary

A hand-drawn coordinate graph showing a decision boundary line $x_1 + x_2 = 3$ separating two classes of data points: red 'x' marks for $y=1$ and blue 'o' marks for $y=0$.

$\rightarrow$ Decision b.
$x_1 + x_2 = 3$

if
$f_{\vec{w},b}(\vec{x}) = g(z) = g(w_1x_1 + w_2x_2 + b)$
$\hookrightarrow$ let $w_1 = 1$ & $w_2 = 1$ & $b = -3$

$\therefore z = x_1 + x_2 + b$
Decision boundary: $z = 0$
$\therefore x_1 + x_2 - 3 = 0$
$x_1 + x_2 = 3$

<mark>$\rightarrow$</mark>

Scanned with CamScanner

![graph or figure — page 25](images/ML Notes/img_p24_1.jpg)

Complex example

A coordinate plane showing a circle centered at the origin. Inside the circle are 'O' marks labeled y=0 and "less than 1". Outside the circle are 'X' marks labeled y=1. The axes are labeled x₁ and x₂. A note points to the equation below saying "polynomial".

$$ f_{\vec{w},b}(\vec{x}) = g(z) = \underbrace{w_1 x_1^2}_{1} + \underbrace{w_2 x_2^2}_{1} + \underbrace{b}_{-1} $$

$$ z = x_1^2 + x_2^2 + (-1) $$
DB: $x_1^2 + x_2^2 = +1$
Equat<sup>n</sup> of circle

We can have even more complex DB -

Two coordinate planes showing non-circular decision boundaries: one is an ellipse and the other is an irregular wavy shape.

Cost Function (Log. Regression)

Cost function gives us a way to measure how well the parameters fits the training data, giving a way to choose better parameters

Scanned with CamScanner

![graph or figure — page 26](images/ML Notes/img_p25_1.jpg)

Training set

|       | tumor size<br/>$x\_1$ | patients age<br/>$x\_n$ | malignant<br/>y |
| ----- | --------------------- | ----------------------- | --------------- |
| $i=1$ | 10                    | 52                      | 1               |
| $i=2$ | 2                     | 73                      | 0               |
| .     | .                     | .                       | 0               |
| .     | .                     | .                       | .               |
| $i=m$ |                       |                         |                 |


$i = 1, 2 \dots m$ (training examples)
$j = 1, 2 \dots n$ (features)
target $y$ is 0 or 1

$$f_{\vec{w},b}(\vec{x}) = \frac{1}{1 + e^{-(\vec{w} \cdot x + b)}}$$

How to chose $w$ & $b$?

```description
A small sketch of a convex parabola labeled J above it and \vec{w},b to the right.
```

If we plot cost as in linear reg then we get non-convex curve with multiple local minimas

```description
A graph showing a non-convex curve with multiple peaks and valleys. The vertical axis is labeled J(\vec{w},b) and the horizontal axis is labeled \vec{w},b. The text "non convex" is written above the curve.
```

$\therefore$ Squared Error Cost $f(n)$ isnt a good choice

Scanned with CamScanner

![table — page 27](images/ML Notes/img_p26_1.jpg)

Logistic loss function

$$ L(f_{\vec{w},b}(\vec{x}^{(i)}), y^{(i)}) = \begin{cases} -\log(f_{\vec{w},b}(\vec{x}^{(i)})) & \text{if } y^{(i)}=1 \\ -\log(1 - f_{\vec{w},b}(\vec{x}^{(i)})) & \text{if } y^{(i)}=0 \end{cases} $$

For y=1

| f(wb) | J(wb) (loss)               |
| ----- | -------------------------- |
| 0     | \[high value at point C]   |
| 0.5   | \[medium value at point B] |
| 1     | 0 (at point A)             |


Handwritten graph of the logistic loss function for y=1, showing loss decreasing as the predicted value f(wb) approaches 1. To the right, a smaller coordinate system shows log(f) and -log(f) curves with the note "since o/p is always b/w 0 & 1".

when $y^{(i)} = 1$
at point A: predicted value = $f_{\vec{w},b}(\vec{x}^{(i)}) \rightarrow 1$
$\therefore$ loss $\rightarrow 0$ :)

at point B: if $f_{\vec{w},b}(\vec{x}^{(i)}) = 0.5$
ie its says 50% chances, but it is really malig
then we see at B, loss is $\uparrow$

at C, if it says 0.1, ie 10% chance but
actually it is malignant, then ~~we see~~
at ~~A~~, loss is really $\uparrow$.

Scanned with CamScanner

![table — page 28](images/ML Notes/img_p27_1.jpg)

if $y^{(i)} = 0$

$J(\vec{w}, b)$

Graph showing the function -log(1-f) for y=0, with an asymptote at 1 and point A at the origin.

point A similar to $y=1$, if $f_{\vec{w},b}(\vec{x}) \rightarrow 0$, $loss \rightarrow 0$

Cost =
$$J(\vec{w}, b) = \frac{1}{m} \sum_{i=1}^{m} \underbrace{L(f_{\vec{w},b}(x^{(i)}) - y^{(i)})^2}_{loss \text{ (previous page)}}$$

$\therefore$ Find $w, b$ to $\downarrow \downarrow$ cost

## Simplified Cost Function

$$L(f_{\vec{w},b}(x^{(i)}), y^{(i)})^2 = -y^{(i)} \log(f_{\vec{w},b}(\vec{x}^{(i)})) - (1 - y^{(i)}) \log(1 - f_{\vec{w},b}(x^{(i)}))$$

> Just a combined form of loss fcn) of on previous (-2) page

Scanned with CamScanner

![graph or figure — page 29](images/ML Notes/img_p28_1.jpg)

cost function $\rightarrow$ convex only 1 minima

<u>loss</u> $L(f_{\vec{w},b}(\vec{x}^{(i)}), y^{(i)}) = -y^{(i)} \log(f_{\vec{w},b}(\vec{x}^{(i)})) - (1-y^{(i)}) \log(1 - f_{\vec{w},b}(\vec{x}^{(i)}))$

<u>cost</u> $J(\vec{w},b) = \frac{1}{m} \sum_{i=1}^{m} [L(f_{\vec{w},b}(\vec{x}^{(i)}), y^{(i)})]$
$= -\frac{1}{m} \sum_{i=1}^{m} (y^{(i)} \log(f_{\vec{w},b}(\vec{x}^{(i)})) + (1-y^{(i)}) \log(1 - f_{\vec{w},b}(\vec{x}^{(i)})))$

Although there are so many cost fcn, we choose this because of maximum likelihood

Implementing GD:

Training LR:

1. Find $\vec{w}$ and $b$
2. Then give model $\vec{x} =$ age, size of tum & other param
3. Model predict
$f_{\vec{w},b}(\vec{x}) = \frac{1}{1 + e^{-(\vec{w}\vec{x}+b)}}$ $P(y=1)$ & $P(y=0)$

Scanned with CamScanner

For implementation, we repeat until loss is $\downarrow \downarrow$ with simultaneous update of $w$ and $b$.

$$J(\vec{w}, b) = -\frac{1}{m} \sum_{i=1}^{m} [y^{(i)} \log(f_{\vec{w},b}(\vec{x}^{(i)})) + (1-y^{(i)}) \log(1-f_{\vec{w},b}(\vec{x}^{(i)}))]$$

repeat {
    for $j = 1 \dots n$     for all features
    $w_j = w_j - \alpha \frac{\partial}{\partial w_j} J(\vec{w}, b)$

    $b = b - \alpha \frac{\partial}{\partial b} J(\vec{w}, b)$
}

$$\frac{\partial J(\vec{w}, b)}{\partial w_j} = \frac{1}{m} \sum_{i=1}^{m} (f_{\vec{w},b}(\vec{x}^{(i)}) - y^{(i)}) x_j^{(i)}$$ <sup>$j^{th}$ feature of train example</sup>

$$\frac{\partial J(\vec{w}, b)}{\partial b} = \frac{1}{m} \sum_{i=1}^{m} (f_{\vec{w},b}(\vec{x}^{(i)}) - y^{(i)})$$

$\rightarrow$

Scanned with CamScanner

Equat<sup>n</sup> on previous page might look exactly similar to ~~toa~~ linear R. But, func<sup>n</sup> $f$ is different in both

Linear Regression $f_{\vec{w},b}(\vec{x}) = \vec{W} \cdot \vec{x} + b$

Logistic $f_{\vec{w},b}(\vec{x}) = \frac{1}{1 + e^{-(\vec{W} \cdot \vec{x} + b)}}$

Same concepts
* Learning curve monitoring
* Vectorized implem
* Feature scaling (to speed up GD)

## The Problem of Overfitting

| Underfitting     | Generalization        | Overfitting                         |
| ---------------- | --------------------- | ----------------------------------- |
| Linear fit plot  | Quadratic fit plot    | High-degree polynomial fit plot     |
| $w\_1x + b$      | $w\_1x + w\_2x^2 + b$ | $w\_1x + w\_2x^2 + w\_3x^3 + \dots$ |
| doesn't fit well | fits pretty well      | fits extremely well                 |
| Underfitting     | Generalization        | Overfitting                         |
| $\uparrow$ bias  | just right            | $\uparrow$ variance                 |
|                  | GOAL                  | error = 0                           |


Scanned with CamScanner

![table — page 32](images/ML Notes/img_p31_1.jpg)

CLASSIFICATION

Three plots showing Underfit (linear decision boundary), just right (quadratic/curved boundary), and Overfit (complex, wiggly boundary) for a classification problem with circles and crosses.

Underfit | just right | Over fit

## Adressing Overfitting
① Collect mor training data
② Check if we can use fewer features
A greater # features will < $\downarrow$ training examples causes overfitting. To avoid, use feature select to select subset of most relevant features
③ Regularization : when we have (suppose 100) features, and all are IMP (cant eliminate any). In this case, instead of just removing ( & being harsh) we $\downarrow$ the value of paramenter (reduce impact of that feature gently).
<sub>param = 0</sub>

Two plots of price vs feature. The left plot shows a high-variance wiggly line. An arrow points to the right plot which shows a smoother version of the same line.

$$f(x) = 28x + 385x^2 + 39x^3 + 174x^4 + 100$$ $\xrightarrow{reg}$ $$f(x) = 128x + 0.23x^2 + 0.00014x^3 + 0.00001x^4 + 10$$

> elimination means setting $w = 0$ instead of 174 ($\uparrow$ value)

> smaller values of $w_j$

Scanned with CamScanner

![graph or figure — page 33](images/ML Notes/img_p32_1.jpg)

Recap - Addressing regularization
① Collect more data
② Feature Select<sup>n</sup>
③ Regularization ($\downarrow$ size of parameters)

Cost Function with Regularization
If we have $w_1, w_2 \dots w_{100}$ parameters, we dont know which param is imp & which isn't. so we penalize every param by:
$\hookrightarrow$ gently mild them

$$ J(\vec{w},b) = \frac{1}{2m} \sum_{i=1}^{m} (f_{\vec{w},b}(x^{(i)}) - y^{(i)})^2 + \underbrace{\frac{\lambda}{2m} \sum_{j=1}^{n} w_j^2}_{\text{reg. term}} $$

$\lambda$ = regularizat<sup>n</sup> param
$\downarrow$
only to make sure both these terms are scaled by $1/2m$

some might have $\dots + \frac{\lambda}{2m} b^2$
(it doesnt matter) $\rightarrow$ optional

$\lambda$ defines tradeoff (option of how one balance b/w fitting of data curve to keeping $w_j$ smaller)

if $\lambda = 0$ (it will overfit)
if $\lambda$ is $\uparrow \uparrow \uparrow$ (it will underfit)
if $\lambda$ = just right (it gives generalizat<sup>n</sup>)

Scanned with CamScanner

# Regularized Linear Regression

$$\min_{\vec{w},b} J(\vec{w},b) = \min_{\vec{w},b} \left[ \underbrace{\frac{1}{2m} \sum_{i=1}^{m} (f_{\vec{w},b}(\vec{x}^{(i)}) - y^{(i)})^2}_{\text{orig cost } f(n)} + \underbrace{\frac{\lambda}{2m} \sum_{j=1}^{n} w_j^2}_{\text{Reg term}} \right]$$

$\therefore$ Now GD algo remains same
but $\frac{\partial J}{\partial w_j}$ changes and $\frac{\partial J}{\partial b}$ remains same
(bc2 we don't reg. $b$)

$$\frac{\partial}{\partial w_j} J(\vec{w},b) = \frac{1}{m} \sum_{i=1}^{m} (f_{\vec{w},b}(\vec{x}^{(i)}) - y^{(i)}) x_j^{(i)} + \frac{\lambda}{m} w_j$$

Print out

# Regularized Logistic Reg
similar to above for logistic as well

$$J(\vec{w},b) = \min_{\vec{w},b} \sum_{i=1}^{m} (\underbrace{\dots}_{\text{cost } f(n)}) + \frac{\lambda}{2m} \sum_{j=1}^{n} w_j^2$$

& the change in $\frac{\partial}{\partial w_j} J(\vec{w},b)$ is

$$\Rightarrow \frac{1}{m} \sum_{i=1}^{m} [(\underbrace{f_{\vec{w},b}(\vec{x}^{(i)})}_{\text{logistic } f(n)} - y^{(i)}) x_j^{(i)}] + \frac{\lambda}{m} w_j$$

Urvi Jain

Scanned with CamScanner