Recall the equation:
$$
{\frac{1}{T}=A+B\ln(R)+C[\ln(R)]^3}
$$
The coefficients A, B, and C are calibration coefficients that are specific to the thermistor's resistance-temperature characteristics and resistance unit conventions.

**1. How are these coefficients determined?**
You have three unknowns:
$$
A, B, \text{and }C
$$
You need three independent equations to solve for three unknowns.

We can construct these three simultaneous equations. Each at a specific temperature to a specific unknown.
$$

\frac{1}{T_1}=A+B\ln(R_1)+C[\ln(R_1)]^3 \newline
\frac{1}{T_2}=A+B\ln(R_2)+C[\ln(R_2)]^3 \newline
\frac{1}{T_3}=A+B\ln(R_3)+C[\ln(R_3)]^3 \newline
$$
We can express it in the form of a matrix:
$$
\begin{bmatrix} 1 & \ln(R_1) & [\ln(R_1)]^3\\ 1 & \ln(R_2) & [\ln(R_2)]^3\\ 1 & \ln(R_3) & [\ln(R_3)]^3 \end{bmatrix} \begin{bmatrix} A\\B\\C \end{bmatrix} = \begin{bmatrix} 1/T_1\\ 1/T_2\\ 1/T_3 \end{bmatrix}
$$
Or simply:
$$
\mathbf{M}\mathbf{x}=\mathbf{b}
$$
