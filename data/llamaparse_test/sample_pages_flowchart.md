

<!-- PAGE 4 -->

Linear Reg (P2)

```mermaid
graph TD
    A[training set] -- fed to --> B[learning algorithm]
    B -- produce --> C[f]
    X((X)) -- I/P --> C
    C -- O/P --> Y((ŷ))
    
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
    X((X)) -- I/P feature --> F((f))
    F -- model --> Y((ŷ))
    Y --> E[estimated / predicted value]
    Y --> P[O/P - predict<sup>h</sup>(estimated y)]
    Y -.-> T[actual target value]
```

How to represent f?

If we assume (for now) that f is a straight line:
$$ \hat{y} = f(x) $$
$$ f_{w,b}(x) = wx + b $$

w and b are numbers and predicted $\hat{y}$ will depend on x (I/P feature)

$f_{w,b}(x) =$ f is a f(n), which takes x and depending of w & b it gives $\hat{y}$.

Scanned with CamScanner


<!-- PAGE 5 -->

A hand-drawn graph on lined paper showing a scatter plot with a line of best fit. The y-axis is labeled 'y' and the x-axis is labeled 'x'. To the right of the graph are the equations $f_{w,b}(x) = wx + b$ and $f(x) = wx + b$.

This is a linear line : linear regression with one variable / Univariate linear reg.
$\hookrightarrow$ (Single feature $x$)

\- - - - - LAB - - - - -

## <mark>Cost Function</mark>
Cost fcn tells us how well a model is doing
So that we can try to make it better

## Training set

| size in feet² (x)<br/>features | price $1000's<br/>target |
| ------------------------------ | ------------------------ |
| 2104                           | 460                      |
| 1416                           | 232                      |
| .                              | .                        |
| .                              | .                        |


Model: $f_{w,b}(x) = wx + b$

$w, b =$ parameters

Scanned with CamScanner
