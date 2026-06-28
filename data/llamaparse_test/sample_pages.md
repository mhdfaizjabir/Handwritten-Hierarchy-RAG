

<!-- PAGE 6 -->

Parameters: Variables you adjust during training to improve the model. They are also known as co-efficients / weights.

| Linear Function Visualizations<br/>Chart 1 (Horizontal) | Linear Function Visualizations<br/>Chart 2 (Slope 0.5, Intercept 0) | Linear Function Visualizations<br/>Chart 3 (Slope 0.5, Intercept 1) |
| ------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| $f(x) = 0 \cdot x + 2.5$                                | $f(x) = 0.5 \cdot x + 0$                                            | $f(x) = 0.5 \cdot x + 1$                                            |
| $\hat{y} = 2.5$                                         |                                                                     |                                                                     |
| $w = 0$                                                 | $w = 0.5$                                                           | $w = 0.5$                                                           |
| $b = 2.5$                                               | $b = 0$                                                             | $b = 1$                                                             |


Linear Regression: - choose values of params $w$ and $b$ such that straight line you get for $f(x)$ somehow fits the data <mark>well</mark>
passing roughly / somewhere close to almost all train<sup>g</sup> ex

Scatter plot showing data points as red crosses and a blue regression line labeled f(x). A specific point x(i) is highlighted, showing the actual value y(i) and the predicted value y-hat(i) on the line.

$$\hat{y}^{(i)} = f_{w,b}(x^{(i)})$$

$$f_{w,b}(x^{(i)}) = wx^{(i)} + b$$

Scanned with CamScanner


<!-- PAGE 7 -->

Que: How do you chose values of w and b such that value of $\hat{y}^{(i)}$ (predicted) is close to $y^{(i)}$ (target)

For this, we will see how well a line fits training data. This is measured by cost fcn

## Cost Function
### Squared Error Cost Function
$$J(w,b) = \frac{1}{2m} \sum_{i=1}^{m} (\hat{y}^{(i)} - y^{(i)})^2$$

[annotation: arrow pointing to $m$ in summation] # of traing ex
[annotation: arrow pointing to $2$ in exponent] sq of error terms
[annotation: bracket under $(\hat{y}^{(i)} - y^{(i)})$] error
[annotation: arrow pointing to $2m$] averge calc because we will have large DS

Since $\hat{y}$ is predicted value, we can rewrite as
$$J(w,b) = \frac{1}{2m} \sum_{i=1}^{m} (f_{w,b}(x^{(i)}) - y^{(i)})^2$$

## Cost function intuition
**Recap:**

| Model      | f\_{w,b}(x) = wx + b                                      |
| ---------- | --------------------------------------------------------- |
| Parameters | w, b                                                      |
| cost f(n)  | J(w,b) = 1/2m \sum\_{i=1}^{m} (\hat{y}^{(i)} - y^{(i)})^2 |
| Goal       | minimize\_{w,b} J(w,b)                                    |


[annotation: "predicted" under $\hat{y}^{(i)}$ and "target" under $y^{(i)}$ in the table]

Scanned with CamScanner


<!-- PAGE 8 -->

Simplified Version:
lets assume that $b = 0$ in our $eq^n$

$f_w(x) = wx$ $b = 0$

($b = 0 \therefore$ line pass through origin) line passing through origin

$$J(w) = \frac{1}{2m} \sum_{i=1}^{m} (f_w(x^{(i)}) - y^{(i)})^2$$
$\uparrow$
$wx^{(i)}$ (since $b = 0$)

Visualization:
lets suppose we have points as
(1,1) , (2,2) , (3,3) ....
we start by keeping $w = 0, 0.5, -1, 1$ --
and plot graph b/w $w$ and $J(w)$
for cost:

| w    | J(w) |
| ---- | ---- |
| -0.5 | 1.2  |
| 0    | 1    |
| 0.5  | 0.4  |
| 1    | 0    |
| 1.5  | 0.4  |
| 2    | 1.1  |


Goal of linear regression:- $\underset{w,b}{\text{Minimize }} J(w,b)$

Scanned with CamScanner
