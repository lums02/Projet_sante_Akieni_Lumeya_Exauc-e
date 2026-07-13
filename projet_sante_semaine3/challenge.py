# ============================================================
# AKIENI ACADEMY — Projet Sante Publique
# Semaine 3 — CHALLENGE ENTREPRISE — DEMANDE DU MINISTRE : RAPPORT D'ETAT SANITAIRE DE PARTEMENTAL
# Notions S2 : variables, types, input(), f-strings, conversion
# Notions S3 : if/elif/else, conditions composees or/and/not
# ============================================================

# 1. Declaration desdifférents variables pour les 5 hopitaux 
# HOPITAL 1
nom_H1= 'CHU Brazzaville'
lits_totaux_H1 = 320 
lits_occupes_H1 = 298 
nb_medecins_H1 = 47
Meds_rupture_H1 = 2
Meds_alerte_H1 = 2

# HOPITAL 2

nom_H2= 'Hopital Pointe-Noire'
lits_totaux_H2 = 180
lits_occupes_H2 = 143 
nb_medecins_H2 = 22
Meds_rupture_H2 = 0
Meds_alerte_H2 = 1

# HOPITAL 3

nom_H3= 'Hopital Dolisie'
lits_totaux_H3 = 95
lits_occupes_H3 = 91 
nb_medecins_H3 = 8
Meds_rupture_H3 = 1
Meds_alerte_H3 = 2

# HOPITAL 4

nom_H4= 'Hopital Owando'
lits_totaux_H4 = 45
lits_occupes_H4 = 32 
nb_medecins_H4 = 3
Meds_rupture_H4 =3
Meds_alerte_H4 = 0

#HOPITAL 5

nom_H5= 'CMS Impfondo'
lits_totaux_H5 = 20
lits_occupes_H5 = 19 
nb_medecins_H5 = 1
Meds_rupture_H5 =2
Meds_alerte_H5 = 1

# 2 Calcule de métrique

# HOPITAL 1

taux_occupationH1 = (lits_occupes_H1/lits_totaux_H1)*100
if taux_occupationH1 >95 :
    occupation_H1 = '[CRI]'
elif taux_occupationH1 >85:
    occupation_H1 = '[ALT]'
else:
    occupation_H1 = '[OK]'

if Meds_rupture_H1 >=2 or taux_occupationH1 >95 :
    niveau_global_H1 = '[CRITIQUE]'
elif Meds_rupture_H1 >= 1 or taux_occupationH1 >85 :
    niveau_global_H1 ='[PREOCCUPANT]'
elif Meds_alerte_H1 >= 2 and nb_medecins_H1 <5:
    niveau_global_H1 ='[PREOCCUPANT]'
else :
    niveau_global_H1 = '[SATISFAISANT]'

#HOPITAL 2 

taux_occupationH2 = (lits_occupes_H2/lits_totaux_H2)*100
if taux_occupationH2 >95 :
    occupation_H2 = '[CRI]'
elif taux_occupationH2 >85:
    occupation_H2 = '[ALT]'
else:
    occupation_H2 = '[OK]'

if Meds_rupture_H2 >=2 or taux_occupationH2 >95 :
    niveau_global_H2 = '[CRITIQUE]'
elif Meds_rupture_H2 >= 1 or taux_occupationH2 >85 :
    niveau_global_H2 ='[PREOCCUPANT]'
elif Meds_alerte_H2 >= 2 and nb_medecins_H2 <5:
    niveau_global_H2 ='[PREOCCUPANT]'
else :
    niveau_global_H2 = '[SATISFAISANT]'


#HOPITAL 3

taux_occupationH3 = (lits_occupes_H3/lits_totaux_H3)*100
if taux_occupationH3 >95 :
    occupation_H3 = '[CRI]'
elif taux_occupationH3 >85:
    occupation_H3 = '[ALT]'
else:
    occupation_H3 = '[OK]'

if Meds_rupture_H3 >=2 or taux_occupationH3 >95 :
    niveau_global_H3 = '[CRITIQUE]'
elif Meds_rupture_H3 >= 1 or taux_occupationH3 >85 :
    niveau_global_H3 ='[PREOCCUPANT]'
elif Meds_alerte_H3 >= 2 and nb_medecins_H3 <5:
    niveau_global_H3 ='[PREOCCUPANT]'
else :
    niveau_global_H3 = '[SATISFAISANT]'

#HOPITAL 4

taux_occupationH4 = (lits_occupes_H4/lits_totaux_H4)*100
if taux_occupationH4 >95 :
    occupation_H4 = '[CRI]'
elif taux_occupationH4 >85:
    occupation_H4 = '[ALT]'
else:
    occupation_H4 = '[OK]'

if Meds_rupture_H4 >=2 or taux_occupationH4 >95 :
    niveau_global_H4 = '[CRITIQUE]'
elif Meds_rupture_H4 >= 1 or taux_occupationH4 >85 :
    niveau_global_H4 ='[PREOCCUPANT]'
elif Meds_alerte_H4 >= 2 and nb_medecins_H4 <5:
    niveau_global_H4 ='[PREOCCUPANT]'
else :
    niveau_global_H4 = '[SATISFAISANT]'


#HOPITAL 2 

taux_occupationH5 = (lits_occupes_H5/lits_totaux_H5)*100
if taux_occupationH5 >95 :
    occupation_H5 = '[CRI]'
elif taux_occupationH5 >85:
    occupation_H5 = '[ALT]'
else:
    occupation_H5 = '[OK]'

if Meds_rupture_H5 >=2 or taux_occupationH5 >95 :
    niveau_global_H5 = '[CRITIQUE]'
elif Meds_rupture_H5 >= 1 or taux_occupationH5 >85 :
    niveau_global_H5 ='[PREOCCUPANT]'
elif Meds_alerte_H5 >= 2 and nb_medecins_H5 <5:
    niveau_global_H5 ='[PREOCCUPANT]'
else :
    niveau_global_H5 = '[SATISFAISANT]'

compt_niveau = 0
if niveau_global_H1 == '[CRITIQUE]':
    compt_niveau += 1 
if niveau_global_H2 == '[CRITIQUE]':
    compt_niveau += 1 
if niveau_global_H3 == '[CRITIQUE]':
    compt_niveau += 1 
if niveau_global_H4 == '[CRITIQUE]':
    compt_niveau += 1 
if niveau_global_H5 == '[CRITIQUE]':
    compt_niveau += 1  

sum_rupture = Meds_rupture_H1+Meds_rupture_H2+Meds_rupture_H3+Meds_rupture_H4+Meds_rupture_H5
print("="*80)
print(" TABLEAU DE BORD SANITAIRE - MINISTERE DE LA SANTE")
print("Date : le 05 juillet 2026  | Pour le conseil des Ministres ")
print("=" *80)
print("HOPITAL                  OCCUPATION        ALERTES         NIVEAU GLOBAL")
print(f'{nom_H1}        {taux_occupationH1:.2f} {occupation_H1}         {Meds_rupture_H1}R + {Meds_alerte_H1}A          {niveau_global_H1}')
print(f'{nom_H2}   {taux_occupationH2:.2f} {occupation_H2}          {Meds_rupture_H2}R + {Meds_alerte_H2}A        {niveau_global_H2}')
print(f'{nom_H3}        {taux_occupationH3:.2f} {occupation_H3}         {Meds_rupture_H3}R + {Meds_alerte_H3}A          {niveau_global_H3}')
print(f'{nom_H4}         {taux_occupationH4:.2f} {occupation_H4}          {Meds_rupture_H4}R + {Meds_alerte_H4}A          {niveau_global_H4}')
print(f'{nom_H5}           {taux_occupationH5:.2f} {occupation_H5}         {Meds_rupture_H5}R + {Meds_alerte_H5}A          {niveau_global_H5}')

print('_'*80)

print(f'{compt_niveau} hopitaux sur 5 en situation CRITIQUE')
print(f'{sum_rupture} ruptures de stock identifiees à l\'echelle nationale')
print('RECOMMANDATION PRIORITAIRE : Mobiliser la réserve nationale PNA')

print('='*80)