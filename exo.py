import math
import random

a = 0
s = 0
J = 1
f = 0
i = 0
p = 0
n = 0
list = []
"""
n = int(input("Entrez un nombre entier positif : "))
"""
#exercice 10
def est_pair(x):
	return x % 2 == 0


#exercice 13
def est_bissextile(n):
	if n % 4 == 0 and n % 100 != 0 or n % 400 == 0:
		print("bissextile")
	else:
		print("non bissextile")



#exercice 14
def puissance(f):
	p = int(input("Entrez une puissance (entier positif) : "))
	for i in range(p):
		S =S+n**J
		J+=1
	print(f"{n} élevé à la puissance {p} est égal à {i}")



#exercice 15
def multi_7(f):
	for i in range(f):
		if i % 7 == 0:
			list.append(i)
	print(list)



#exercice 16
def mult_7_pas_3_5 (f):
	for s in range(f):
		if s % 7 == 0 and s % 3 != 0 and s % 5 != 0:
			list.append(s)
	print(list)	



#exercice 17
def est_parfait(f):
	somme_diviseurs = 0
	for i in range(1, f):
		if f % i == 0:
			somme_diviseurs += i
	if somme_diviseurs == f:
		print(f"{f} est un nombre parfait.")
	else:
		print(f"{f} n'est pas un nombre parfait.")


#exercice 18
def factorielle(f):
	resultat = 1
	for i in range(1, f + 1):
		resultat *= i
	return resultat


#exercice 19
def suite_u(n):
	u = 4
	for i in range(n):
		u = 2 -(u/2)


#exercice 20
def suite_f(n):
	a, b = 0, 1
	for i in range(n):
		b, a = a + b, b
	return b


#exercice 21
def boucle_while():
	a = 1
	while a < 10:
		print(a)
		a += 2

#exercice 22
def boucle_while_2():
	k = 0
	while k**2 <1000:
	    k +=1

#exercice 23

def somme_impairs(n):
	k = 1
	S = 0
	while k <= n:
		S += (2*k - 1)
		k += 1
	return S

#exercice 24

p = 1000
def compte(n, p):
	annee = 0
	while p < n:
		p = p + (p * 0.02)
		annee += 1
	return annee

#exercice 25

def plus_gd_carre(n):
	i = n
	while 0 < i <= n:
		if i ** 0.5 % 1 == 0:
			return i
		i -= 1

#exercice 26

def comptage(n):
	k = 0
	while k ** k < n:
		k += 1
	return k 

#exercice 27

def valeur_absolue(x):
    if x < 0:
        return -x
    else:
        return x

def somme_diff_abs(n):
    S = 0
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            S += valeur_absolue(i - j)
    return S

#exercice 28
# 1.  10
# 2.  décompose le nombre n chiffre par chiffre, additionne tous ces chiffres, et renvoie le total.
def nb_chiffres(n):
	compte = 0
	while n > 0:
		compte += 1
		n = n // 10
	return compte
print(nb_chiffres(n))

#exercice 29
def carre_parfait(n):
	racine = int(math.sqrt(n))
	return racine * racine == n

def somme_carres(n):
	s = 0
	for i in range(1, n+1):
		if carre_parfait(i):
			s += i
	return s

#exercice 30
def pile_ou_face():
	S = random.randint(1, 2)
	if S == 1 :
		return "pile"
	else :
		return "face"

#exercice 31
def lancer_de_de():
	return random.randint(1, 6)

#exercice 32 
def tirage_monopoly():
	return lancer_de_de() + lancer_de_de()
	
#exercice 33
def simulation():
	S = 0
	for i in range(n):
		lancer_de_de()
		if lancer_de_de() == 6:
			S += 1
	return S

#exercice 34

def six():
	S = 0
	while lancer_de_de() != 6:
		S += 1
	return S

#exercice 35

def syracuse(n):
    if est_pair(n):
        return n // 2
    else:
        return 3 * n + 1

def vol(a):
    list = [a]
    while a != 1:
        a = syracuse(a)
        list.append(a)
    return list

def temps_vol(n):
	return len(vol(n))

def altitude_max(n):
	return max(vol(n))
print(altitude_max(12))


