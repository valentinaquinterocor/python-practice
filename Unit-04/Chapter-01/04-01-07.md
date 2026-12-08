# Unit 4 Chapter 1 Question 7 - Line Em Up

Create a program that takes in a list of integers from the user and puts it into ascending order (smallest to largest).

You will first need to take in $N$, the number of integers in the list. Then use a loop to take in $N$ integers from the user, and append each of them to a list. Use the `sort()` method to put the list in ascending order, then output the sorted list.


## Input Specification

The first input will be an integer, $N$, the number of integers in the list. It is guaranteed that $1 \leq N \leq 100$.

The next $N$ inputs will each be an integer, $x$. It is guaranteed that $-1,000 \leq x \leq 1,000$.


## Output Specification

Output the sorted list, including square brackets.


## Sample Input

```
6
9
42
10
3
27
15
```

## Sample Output

```
[3, 9, 10, 15, 27, 42]
```

## Explanation for Sample Output

The first input, `6`, means 6 integers will follow. After the 6 integers are appended to the list and sorted, they are printed in order from smallest to largest.