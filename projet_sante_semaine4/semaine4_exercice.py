# Initialisation des variables

total_suspects  = 0
total_confirmes = 0
total_deces     = 0
total_actifs    = 0
zones_vertes    = 0
zones_jaunes    = 0
zones_oranges   = 0
zones_rouges    = 0
nb_districts    = 9

for i in range(1, nb_districts + 1):
    print('--- District', i, '---')
    nom_district = input('Nom du district  : ')
    departement  = input('Nom du departement : ')
    suspects     = int(input('Cas suspects     : '))
    confirmes    = int(input('Cas confirmes    : '))
    deces        = int(input('Deces            : '))
    
    cas_actifs = confirmes - deces                       
    if confirmes > 0:
        letalite = (deces/confirmes)*100                     
    else:
        letalite = 0
    if confirmes >= 10:
        alerte = 'ROUGE'
        zones_rouges += 1 
        action = 'URGENCE — intervention immédiate'
                       
    elif confirmes >= 5:
        alerte = 'ORANGE'
        zones_oranges += 1  
        action = 'Envoyer une équipe d\'intervention'     
                
    elif confirmes >= 2:
        alerte = 'JAUNE'
        zones_jaunes += 1   
        action = ' Renforcer la surveillance'                 
    else:
        alerte = 'VERT'
        zones_vertes +=  1
        action = 'Surveillance standard'  
    total_suspects  +=  suspects
    total_confirmes += confirmes                   
    total_deces     += deces                  
    total_actifs    += cas_actifs                   
    print('  Alerte   :', alerte)
    print('  Actifs   :', cas_actifs)
    print('  Letalite :', round(letalite, 1), '%')
    print('  Action   :', action)
    print()
print('=======================================')
print('      RAPPORT NATIONAL MPOX 2025       ')
print('=======================================')
print('Districts analyses   :', nb_districts)
print('Total suspects       :', total_suspects)
print('Total confirmes      :', total_confirmes)
print('Total deces          :', total_deces)
print('Total cas actifs     :', total_actifs)
print('Zones VERTES         :', zones_vertes)
print('Zones JAUNES         :', zones_jaunes)
print('Zones ORANGES        :', zones_oranges)
print('Zones ROUGES         :', zones_rouges)
print('=======================================')