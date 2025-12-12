# Programas para la calculadora Casio CFX-9850G

Estos programas son para análisis numérico. Tienen algunos requisitos antes de poder ser usados.

Se usarán los siguientes símbolos importantes
- `↲` indica un salto de linea. Tecla `EXE`
- `⊳` indica output. Apartado `PRGM`, `F5`

## Jacobi

Este programa requiere una lista del tamaño de la matriz asociada. Digamos si la matriz asociada al SEL es de $3\times 3$ entonces se requiere una lista de tamaño 3.

```ruby
Fill(0,List 1)↲
"VARS 0,0,0"↲
X→0:Y→0:Z→0 ↲                       # Se colocan 3 variables en cero. Si el sistema tiene 4 variables se añade 1
"ITERATIONS":?→C↲
For 1→I To C↲
"ITERATION":I⊳
(1/a_11)×(b_1 - a_12 Y - a_13 Z)→S⊳ # Se despeja X
(1/a_22)×(b_2 - a_21 X - a_23 Z)→T⊳  # Se despeja Y
(1/a_33)×(b_3 - a_31 X - a_32 Y)→U⊳  # Se despeja Z
Abs (S-X)→List 1[1]↲
Abs (T-Y)→List 1[2]↲
Abs (U-Z)→List 1[3]↲
"ERR"↲
Max(List 1)⊳
S→X:T→Y:U→Z↲
Next↲
"EOF"
```

## Gauss Seidel

Del mismo modo que Jacobi:

```ruby
Fill(0,List 1)↲
"VARS 0,0,0"↲
X→0:Y→0:Z→0 ↲                       # Se colocan 3 variables en cero. Si el sistema tiene 4 variables se añade 1
"ITERATIONS":?→C↲
For 1→I To C↲
"ITERATION":I⊳
X→S:Y→T:Z→U↲
(1/a_11)×(b_1 - a_12 Y - a_13 Z)→X⊳  # Se despeja X
(1/a_22)×(b_2 - a_21 X - a_23 Z)→Y⊳  # Se despeja Y
(1/a_33)×(b_3 - a_31 X - a_32 Y)→Z⊳  # Se despeja Z
Abs (X-S)→List 1[1]↲
Abs (Y-T)→List 1[2]↲
Abs (Z-U)→List 1[3]↲
"ERR"↲
Max(List 1)⊳
Next↲
"EOF"
```

## Condicionamiento Norma 1

En este programa se usa `Mat→List(A,I)`. Esto se obtiene con la siguiente combinación de teclas:
1. `OPTN`
2. `F2`
3. `F2`
Básicamente con esto se entra al entorno matriz, y se busca la iésima fila.

```ruby
"DIM SEL":?→K↲
Fill(0,List 1)↲
Fill(0,List 2)↲
"MAT A":Mat A⊳
For 1→I To K↲
Sum Abs Mat→List(A,I)⊳
Ans→List 1[I]↲
Next↲
Fill(0,Mat B)↲
"MAT A⁻¹":Mat A⁻¹→Mat B↲
Mat B⊳
For 1→I To K↲
Sum Abs Mat→List(B,I)⊳
Ans→List 2[I]↲
Next↲
"CONDICIONAM"↲
Max(List 1)×Max(List 2)⊳
"EOF"
```

## Ecuaciones no lineales

### Método de Bolzano

Este programa requiere que se carge la función a aproximar en otro programa que se llame "FUNC ENL"

```ruby
"INTERVALO INF"?->A
"INTERVALO SUP"?->B
"ERROR"?->R
1->I
Do
"ITERACION":I *show*
I+1->I
"F(A)":A->X:Prog "FUNC ENL":T->E *show*
"F(B)":B->X:Prog "FUNC ENL":T->F *show*
"F(A)xF(B)<0?":ExF *show*
If ExF>=0
Then "EOF":Stop
IfEnd
"N=1/2(A+B)="
1/2x(A+B)->N:N->X *show*
"F(N)=":Prog "FUNC ENL":T->M *show*
If ExM<0
Then "N->B I=[A,N]":N->B
Else "N->A I=[N,B]":N->A
IfEnd
"NUEVO INTERVAL INF":A *show*
"NUEVO INTERVAL SUP":B *show*
"ERR (B-A)/2":(B-A)/2 *show*
LpWhile (B-A)/2>=R
"EOF"
```

## Integracion

### Trapecio

Este programa usa `FUNC ENL` (función para ecuaciones no lineales) para evaluar $f(x)$.

Si bien `FUNC ENL` no fue creado inicialmente para las integrales, es útil no tener que cambiar 100 veces la funcion. Además no cambio el nombre de `FUNC ENL` porque debería cambiar todos los demás programas también.
```ruby
"H"?->H:"A"?->A:"B"?->B
A->X
Prog "FUNC ENL"
T->S
B->X
Prog "FUNC ENL"
T+S->S
0->J
For (H+A)->I To (B-H) Step H
I->X
Prog "FUNC ENL"
J+T->J
Next
(H/2)(S+2J) *show*
```

### Simpson 3 puntos

```ruby
"H"?->H:"A"?->A:"B"?->B
A->X
Prog "FUNC ENL"
T->S
B->X
Prog "FUNC ENL"
T+S->S
(B-A)/H->N
0->J
For 1->I To ((N-2)/2)
2IxH+A->X
Prog "FUNC ENL"
J+T->J
Next
For 1->I To (N/2)
(2I-1)xH+A->X
Prog "FUNC ENL"
J+2T->J
Next
(H/3)(S+2J) *show*
```
