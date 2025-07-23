# Programas para la calculadora Casio CFX-9850G

```json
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
