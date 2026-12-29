# TP N°1 : Pose, transformations homogènes et MGD d'un robot RRR plan

**Nom et prénom :** À COMPLÉTER  **Groupe :** À COMPLÉTER  **Date :** À COMPLÉTER

> Brouillon de travail. Les mentions **À COMPLÉTER** demandent une mesure Simscape ou une capture.
> Les figures incluses sont calculées par `verification/verify.py` : ce ne sont pas des captures Simscape.
> `tools/build_models.m` écrit les mesures Simscape dans `report/mesures_simscape.md`, à recopier ici.
> Les résidus numériques viennent de GNU Octave 9.2. Ils peuvent différer légèrement sous MATLAB.

## Introduction

Ce TP étudie un bras plan à trois articulations rotoïdes, modèle simplifié d'un porte-instrument en chirurgie mini-invasive. La partie 1 décrit la pose d'un solide avec les matrices de rotation et les transformations homogènes. La partie 2 établit le MGD, le valide sous Simscape et génère une trajectoire articulaire.

---

## Partie 1 : Pose et transformations

### Q1.1 Propriétés de SO(3)

```math
R_z(\pi/4)=\begin{pmatrix}0{,}7071&-0{,}7071&0\\0{,}7071&0{,}7071&0\\0&0&1\end{pmatrix}
```

- $R^TR=I_3$ : $c^2+s^2=1$ sur la diagonale et $-cs+sc=0$ ailleurs. Les axes restent unitaires et orthogonaux : **longueurs et angles sont conservés**.
- $\det R=c^2+s^2=+1$ : **l'orientation directe du repère est conservée** (pas de symétrie miroir).
- $R_z(-\theta)=R_z(\theta)^T$ car $\cos$ est paire et $\sin$ impaire : **la rotation inverse est la transposée**.

### Q1.2 Vérification

| Test | Résultat |
|---|---|
| `norm(R'*R-eye(3))` | 1,0·10⁻¹⁷ |
| `det(R)` | 1 |
| `norm(Rz(-pi/4)-R')` | 0 |
| `norm(Ry(pi/2)-[0 0 1;0 1 0;-1 0 0])` | 6,1·10⁻¹⁷ |

**Analyse.** Les réels sont codés en double précision (précision relative 2,2·10⁻¹⁶). π n'est pas représentable exactement, donc `cos(pi/2)` vaut 6,1·10⁻¹⁷ et non 0. Un résidu de cet ordre est un zéro numérique.

### Q1.3 Composition

a) Repère courant : $R=R_z(\pi/3)\,R_y(\pi/6)$.
b) Repère fixe : $R'=R_y(\pi/6)\,R_z(\pi/3)$.
c) Repère courant : **post-multiplication**. Repère fixe : **pré-multiplication**.

### Q1.4 Calcul des deux compositions

```math
R=\begin{pmatrix}0{,}4330&-0{,}8660&0{,}25\\0{,}75&0{,}5&0{,}4330\\-0{,}5&0&0{,}8660\end{pmatrix}\qquad
R'=\begin{pmatrix}0{,}4330&-0{,}75&0{,}5\\0{,}8660&0{,}5&0\\-0{,}25&0{,}4330&0{,}8660\end{pmatrix}
```

Les deux sont des rotations valides (résidus < 10⁻¹⁶, déterminants égaux à 1), mais $\|R-R'\|_F=0{,}7259$ : elles sont **différentes**.

### Q1.5 Non-commutativité

$\|R_A-R_B\|_F=0{,}5575$, $a=[0{,}8660;\,0{,}3536;\,-0{,}3536]$, $b=[0{,}8660;\,0;\,-0{,}5]$, angle = **22,06°**.

**Analyse.** Les mêmes rotations dans un autre ordre envoient le même vecteur à 22° d'écart. Pour un robot, l'ordre des matrices doit suivre celui des articulations, de la base vers l'outil.

### Q1.6 Éléments de la matrice RPY

```math
R=\begin{pmatrix}c_\psi c_\theta & c_\psi s_\theta s_\phi-s_\psi c_\phi & c_\psi s_\theta c_\phi+s_\psi s_\phi\\
s_\psi c_\theta & s_\psi s_\theta s_\phi+c_\psi c_\phi & s_\psi s_\theta c_\phi-c_\psi s_\phi\\
-s_\theta & c_\theta s_\phi & c_\theta c_\phi\end{pmatrix}
```

- $R_{31}=-\sin\theta$, donc $\sin\theta=-R_{31}$.
- $R_{32}^2+R_{33}^2=\cos^2\theta$, donc la racine vaut $|\cos\theta|$. D'où $\theta=\mathrm{Atan2}(-R_{31},\sqrt{R_{32}^2+R_{33}^2})$, avec $\theta\in[-90°,90°]$.
- Si $\cos\theta\neq0$ : $\phi=\mathrm{Atan2}(R_{32},R_{33})$ et $\psi=\mathrm{Atan2}(R_{21},R_{11})$, car $\cos\theta>0$ se simplifie.

### Q1.7 Aller-retour RPY

Angles retrouvés : (20°, −40°, 110°), écart 3,6·10⁻¹⁵ degré. L'aller-retour est exact à la précision machine, car $\theta=-40°$ appartient à $[-90°,90°]$ et $\cos\theta\neq0$.

### Q1.8 Aller-retour ZYZ

Angles retrouvés : (30°, 60°, −45°), `norm(R-R2)` = 0 (à la précision machine). La formule choisit $\beta\in[0,180°]$, ce qui est le cas de 60°.

### Q1.9 Singularité RPY

a) $R=R_y(\pi/2)$, donc ZYZ = **(0, 90°, 0)**. En RPY, $R_{31}=-1$ donne $\theta=90°$ et $\cos\theta=0$. Alors $R_{11}=R_{21}=R_{32}=R_{33}=0$ : les formules donnent Atan2(0, 0), **indéterminé**.

b) Avec $c_\theta=0$ et $s_\theta=1$ dans la matrice de Q1.6 : $R_{12}=c_\psi s_\phi-s_\psi c_\phi=\sin(\phi-\psi)$, $R_{13}=\cos(\phi-\psi)$, $R_{22}=\cos(\phi-\psi)$, $R_{23}=-\sin(\phi-\psi)$, $R_{31}=-1$. C'est la matrice demandée.

c) Pour (30°, 30°) et (60°, 60°), l'écart à $R$ est de 6,5·10⁻¹⁷ et 6,8·10⁻¹⁷ : **même matrice**. Les formules appliquées à $R$ renvoient (0, 90°, 0), car MATLAB définit `atan2(0,0) = 0`.

d) Seule la différence $\phi-\psi$ est fixée : une infinité de couples convient. Pour un poignet, un degré de liberté est perdu. Près de cette pose, une petite variation d'orientation peut exiger des vitesses articulaires très élevées, ce qui est dangereux près d'un patient.

### Q1.10 Inverse d'une transformation homogène

```math
TT^{-1}=\begin{pmatrix}R&t\\0&1\end{pmatrix}\begin{pmatrix}R^T&-R^Tt\\0&1\end{pmatrix}=\begin{pmatrix}RR^T&-RR^Tt+t\\0&1\end{pmatrix}=I_4
```

`norm(Ti-inv(Tbe))` = 0 et `norm(Tbe*Ti-eye(4))` = 0. La formule est préférable à `inv` : une transposée et un produit suffisent, aucune division n'amplifie les arrondis, et la dernière ligne [0 0 0 1] est conservée exactement.

### Q1.11 Lecture de la pose

$t=[0{,}25;\,0{,}15;\,0{,}40]$ m, RPY = (0, 0, 90°) : c'est la rotation simple $R_z(90°)$.

### Q1.12 Rotation autour de la base ou de l'outil

a) Base : $T'=T_{rot}T$ (pré-multiplication). Outil : $T''=T\,T_{rot}$ (post-multiplication).
b) $t'=[0{,}4165;\,0{,}15;\,0{,}2214]$ m et $t''=[0{,}25;\,0{,}15;\,0{,}40]$ m.

**Analyse.** Autour de la base, l'outil décrit un arc et sa position change. Autour de son propre axe, l'origine de l'outil est sur l'axe : seule l'orientation change.

### Q1.13 Changement de repère

$P$ dans la base : **[0,25; 0,20; 0,50]** m. $Q$ dans l'outil : **[0; −0,05; 0]** m.
Contrôle : l'axe $x_e$ est aligné avec $y_b$, donc les 0,05 m de $P$ selon $x_e$ s'ajoutent bien à $y_b$.

### Q1.14 Synthèse : caméra et cible

a) et b)

```math
{}^eT_c=\begin{pmatrix}1&0&0&0\\0&0&-1&0\\0&1&0&0{,}12\\0&0&0&1\end{pmatrix}\qquad
{}^bT_c={}^bT_e\,{}^eT_c=\begin{pmatrix}0&0&1&0{,}25\\1&0&0&0{,}15\\0&1&0&0{,}52\\0&0&0&1\end{pmatrix}
```

c) RPY = (90°, 0, 90°). $\cos\theta=1$ : **pas de singularité**.
d) $M$ dans $R_c$ : **[0; 0; 0,30]** m. La cible est **sur l'axe optique, à 0,30 m**.
e) Pour $R_z(\varphi)$ : $\phi=0$, $\theta=0$, $\psi=\varphi$. $\cos\theta=1$ toujours : la singularité de Q1.9 est **impossible** pour le robot plan.

### Bilan de la partie 1

| Situation | Opération | Produit |
|---|---|---|
| Rotation autour d'un axe du repère courant | Post-multiplication | $T\,T_{rot}$ |
| Rotation autour d'un axe du repère fixe | Pré-multiplication | $T_{rot}\,T$ |
| Point : outil → base | Multiplier par la pose | ${}^bp={}^bT_e\,{}^ep$ |
| Pose inverse : base → outil | Inverser la pose | ${}^eT_b=({}^bT_e)^{-1}$ |

---

## Partie 2 : MGD, Simulink et trajectoire

### Q2.1 Tableau DH

Les axes $z_i$ sont tous parallèles : $\alpha_i=0$. Les axes $x_i$ sont tous dans le même plan, sans décalage selon $z$ : $d_i=0$.

| i | Type | aᵢ (m) | αᵢ (rad) | dᵢ (m) | θᵢ (rad) |
|---|---|---|---|---|---|
| 1 | R | L1 = 0,40 | 0 | 0 | θ1 (variable) |
| 2 | R | L2 = 0,30 | 0 | 0 | θ2 (variable) |
| 3 | R | L3 = 0,20 | 0 | 0 | θ3 (variable) |

### Q2.2 Matrices élémentaires

Pour $i=1,2,3$ :

```math
{}^{i-1}T_i=\begin{pmatrix}c_i&-s_i&0&L_ic_i\\s_i&c_i&0&L_is_i\\0&0&1&0\\0&0&0&1\end{pmatrix}
```

### Q2.3 Produit ⁰T₂

Rotation : $c_1c_2-s_1s_2=c_{12}$ et $s_1c_2+c_1s_2=s_{12}$. Translation en x : $c_1L_2c_2-s_1L_2s_2+L_1c_1=L_1c_1+L_2c_{12}$ ; de même en y.

```math
{}^0T_2=\begin{pmatrix}c_{12}&-s_{12}&0&L_1c_1+L_2c_{12}\\s_{12}&c_{12}&0&L_1s_1+L_2s_{12}\\0&0&1&0\\0&0&0&1\end{pmatrix}
```

### Q2.4 Matrice globale et MGD

```math
{}^0T_3=\begin{pmatrix}c_{123}&-s_{123}&0&x_E\\s_{123}&c_{123}&0&y_E\\0&0&1&0\\0&0&0&1\end{pmatrix}
\qquad
\begin{aligned}x_E&=L_1c_1+L_2c_{12}+L_3c_{123}\\y_E&=L_1s_1+L_2s_{12}+L_3s_{123}\\\varphi_E&=\theta_1+\theta_2+\theta_3\end{aligned}
```

Le bloc 3×3 est $R_z(\varphi_E)$. $\varphi_E$ est l'angle entre $x_0$ et le dernier segment, donc l'orientation de l'instrument.

### Q2.5 Application à la main

Angles cumulés : 30°, 75°, 45°.

- $x_E=0{,}4(0{,}8660)+0{,}3(0{,}2588)+0{,}2(0{,}7071)=$ **0,5655 m**
- $y_E=0{,}4(0{,}5)+0{,}3(0{,}9659)+0{,}2(0{,}7071)=$ **0,6312 m**
- $\varphi_E=$ **45°**

### Q2.6 Cohérence géométrique

| θ | Raisonnement | E (m) |
|---|---|---|
| (0, 0, 0) | bras tendu selon x : 0,4 + 0,3 + 0,2 | (0,9 ; 0) |
| (90°, 0, 0) | bras tendu selon y | (0 ; 0,9) |
| (0, 90°, 0) | segment 1 selon x, segments 2 et 3 selon y | (0,4 ; 0,5) |

Les formules du MGD donnent les mêmes valeurs.

### Q2.7 Modèle complet et vues

**À COMPLÉTER** : capture du modèle, vue 3D et vue de dessus. Allure attendue : configuration 1 de la figure ci-dessous.

![Configurations calculées](../figures/configurations.png)

*Figure 1 : les quatre configurations, calculées avec le MGD.*

### Q2.8 Cohérence analytique / Simscape

| N° | (θ1, θ2, θ3) | x analyt. | y analyt. | x Simscape | y Simscape | Erreur (mm) |
|---|---|---|---|---|---|---|
| 1 | (30, 45, −30) | 0,5655 | 0,6312 | À COMPLÉTER | À COMPLÉTER | À COMPLÉTER |
| 2 | (0, 0, 0) | 0,9000 | 0 | À COMPLÉTER | À COMPLÉTER | À COMPLÉTER |
| 3 | (90, −45, 30) | 0,2639 | 0,8053 | À COMPLÉTER | À COMPLÉTER | À COMPLÉTER |
| 4 | (−60, 90, −45) | 0,6530 | −0,2482 | À COMPLÉTER | À COMPLÉTER | À COMPLÉTER |

Erreur = $1000\sqrt{\Delta x^2+\Delta y^2}$. Sources d'écart possibles : arrondi à 4 décimales du calcul manuel (jusqu'à environ 0,07 mm), affichage, tolérance du solveur.

### Q2.9 Vérification de l'orientation

Attendu : $R_{11}=\cos45°=0{,}7071$ et $R_{21}=\sin45°=0{,}7071$, donc $\varphi_E=\mathrm{Atan2}(R_{21},R_{11})=45°=\theta_1+\theta_2+\theta_3$.
Valeurs lues sur le Transform Sensor : **À COMPLÉTER**.

### Q2.10 Rôle du Mechanism Configuration

Ce bloc fixe les paramètres mécaniques globaux, surtout la **gravité**. Le Solver Configuration fournit les réglages du solveur pour le réseau physique.

- Sans Solver Configuration : une erreur est attendue, car chaque réseau physique doit en contenir un.
- Sans Mechanism Configuration : la documentation MathWorks indique que la gravité appliquée est alors nulle ; le bloc n'est pas obligatoire. Le modèle devrait donc tourner **sans erreur**, avec les mêmes positions.

Messages réellement observés : **À COMPLÉTER**.

### Q2.11 Loi horaire

| t (s) | u | s | ds/du |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 2 | 0,5 | 0,5 | 1,5 |
| 4 | 1 | 1 | 0 |

$ds/du=6u-6u^2$, nulle en $u=0$ et $u=1$. $d^2s/du^2=6-12u=0$ en $u=0{,}5$ : maximum **1,5**. Lecture sur le scope : **À COMPLÉTER**.

### Q2.12 Profils articulaires

![Profils calculés](../figures/profiles.png)

*Figure 2 : profils calculés, degré 3 (gauche) et degré 5 (droite).*

Vitesses maximales théoriques $1{,}5\,\Delta q/T_f$ : **(−33,75 ; 16,88 ; −5,63) °/s** à t = 2 s. Captures et valeurs lues : **À COMPLÉTER**.

Une vitesse nulle aux extrémités évite les à-coups au départ et à l'arrêt, donc les vibrations de l'instrument et les efforts brusques sur les tissus.

### Q2.13 Trajectoire de la pointe

![Trajectoire calculée](../figures/tip_path.png)

*Figure 3 : trajectoire de la pointe, calculée.*

| t (s) | x (m) | y (m) | Simscape |
|---|---|---|---|
| 0 | 0,5655 | 0,6312 | À COMPLÉTER |
| 2 | 0,7622 | 0,1862 | À COMPLÉTER |
| 4 | 0,6530 | −0,2482 | À COMPLÉTER |

Distance à la droite à t = 2 s : **d = 0,152 m**.

**Analyse.** Le MGD est non linéaire (sinus et cosinus) : une droite dans l'espace articulaire devient une courbe dans l'espace cartésien. Pour imposer une droite avec orientation contrôlée, il faut interpoler $(x,y,\varphi)$ puis calculer les angles avec le **modèle géométrique inverse**.

Le filtre des convertisseurs (0,01 s, 2ᵉ ordre) retarde la consigne d'environ 0,02 s. Un écart d'environ 7 mm est donc attendu à t = 2 s dans Simscape. Il est quasi nul à l'arrêt.

### Q2.14 Vitesse de la pointe et durée minimale

Valeurs calculées : 0,358 m/s à t = 2 s, maximum **0,360 m/s** à t ≈ 1,88 s.

```math
T_f^{min}\approx\frac{4\times0{,}360}{0{,}20}\approx 7{,}2\ \text{s}
```

Soit un gain $1/T_f\approx0{,}139$. Vérification calculée : la vitesse maximale vaut alors 0,200 m/s. Mesure Simscape : **À COMPLÉTER**.

### Q2.15 Polynôme de degré 5

| | Degré 3 | Degré 5 |
|---|---|---|
| Maximum de ds/du | 1,5 | 1,875 |
| Vitesse max. de q1 (°/s) | 33,75 | 42,19 |
| Accélération de q1 à t = 0 (°/s²) | −33,75 | 0 |
| Vitesse max. de la pointe (m/s) | 0,360 | 0,449 |

Le degré 5 annule l'accélération aux extrémités : le couple ne saute pas au départ. En contrepartie, la vitesse maximale augmente de 25 %. Captures : **À COMPLÉTER**.

### Q2.16 Rayon d'atteinte

En développant $x_E^2+y_E^2$ avec $\cos a\cos b+\sin a\sin b=\cos(a-b)$, les termes croisés ne contiennent que des différences d'angles cumulés ($\theta_2$, $\theta_2+\theta_3$, $\theta_3$). D'où la formule, où $\theta_1$ disparaît : tourner la base ne change pas la distance à la base.

| Configuration | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| r (m) | 0,8475 | 0,9000 | 0,8475 | 0,6986 |

Les configurations 1 et 3 ont le même rayon : $\theta_2$ et $\theta_3$ y sont opposés et le cosinus est pair. Les bras sont symétriques l'un de l'autre, à une rotation de la base près.

### Q2.17 Espace de travail

$r_{max}=0{,}9$ m. $r_{min}=\max(0,\,2\times0{,}4-0{,}9)=\max(0,\,-0{,}1)=0$. L'espace de travail est un **disque plein** de rayon 0,9 m, d'aire $\pi(0{,}9)^2=$ **2,54 m²** (sans butées ni collisions).

### Q2.18 Configuration dégénérée

Oui. Les trois segments forment un triangle fermé :

```math
\cos\theta_2=\frac{0{,}2^2-0{,}4^2-0{,}3^2}{2\times0{,}4\times0{,}3}=-0{,}875
```

Donc $\theta_2\approx$ **±151,0°** et $\theta_3\approx$ **±75,5°** (même signe). $\theta_1$ est **quelconque** : tourner autour du point E ne le déplace pas. C'est une singularité.

### Q2.19 Trajectoire : positions

| | x (m) | y (m) | φ |
|---|---|---|---|
| qA | 0,5655 | 0,6312 | 45° |
| qB | 0,6530 | −0,2482 | −15° |
| t = 2 s, q = (−15°, 67,5°, −37,5°) | 0,7622 | 0,1862 | 15° |

$\|P_B-P_A\|=$ **0,884 m**, vitesse moyenne de la corde **0,221 m/s**, distance à la droite **0,152 m**. Comparaison à Simscape : **À COMPLÉTER**.

### Q2.20 Trajectoire : vitesses

- Vitesses maximales : (−33,75 ; 16,88 ; −5,63) °/s à t = 2 s.
- Accélérations en t = 0 : (−33,75 ; 16,88 ; −5,63) °/s². L'égalité numérique vient de $6/T_f^2=1{,}5/T_f$ pour $T_f=4$.
- À t = 2 s, σ = (−15°, 52,5°, 15°) et σ̇ = (−33,75 ; −16,875 ; −22,5) °/s = (−0,5890 ; −0,2945 ; −0,3927) rad/s.
- $\dot x=0{,}0294$ m/s, $\dot y=-0{,}3572$ m/s, d'où $v=$ **0,358 m/s**.

Valeur du scope : **À COMPLÉTER**.

### Q2.21 Synthèse

a)

| Modèle DH / analytique | Modèle Simscape / Simulink |
|---|---|
| Repère R0 | World Frame |
| Longueur aᵢ = Lᵢ | Rigid Transform RT_ib, offset +X |
| Variable θᵢ | Revolute Joint, entrée q |
| αᵢ = 0 et dᵢ = 0 | Rigid Transform sans rotation ni offset selon z |
| ⁰T₃ | Transform Sensor (World → F de RT_3b) |
| s(u) et q(t) = qA + s Δq | Clock, Gain, Saturation, Polynomial, Gain, Sum |

b) En général **deux** solutions : coude en haut et coude en bas. L'égalité des rayons des configurations 1 et 3 suggère cette symétrie, avec $\theta_2$ de signe opposé.

c) Le MGD donne la pose de la pointe à partir des angles. Le modèle Simscape reproduit cette chaîne et permet de la valider. La loi polynomiale produit un mouvement doux entre deux configurations. Limites : le chemin de la pointe n'est pas maîtrisé, et la dynamique, les butées et les collisions sont ignorées. Il manque le **modèle géométrique inverse** (et le modèle différentiel) pour suivre une droite.

d) $d_2$ devient la **variable** et $\theta_2$ une **constante**. L'axe $z_1$ doit suivre la direction de glissement : si celle-ci est dans le plan, $\alpha_1$ (et $\alpha_2$) valent ±90° au lieu de 0.

## Conclusion

Ce TP relie la description d'une pose au mouvement d'un robot. La partie 1 montre que l'ordre des rotations compte et que toute représentation à trois angles possède des singularités. La partie 2 donne le MGD du robot RRR plan, obtenu par la méthode DH et confirmé par un raisonnement géométrique. La loi polynomiale assure un départ et un arrêt doux, mais la pointe s'écarte de 0,15 m de la droite et dépasse 0,20 m/s si le mouvement dure 4 s : il faut environ 7,2 s. Le modèle géométrique inverse serait l'étape suivante.

Bilan de la validation Simscape : **À COMPLÉTER** après les mesures.
Difficultés rencontrées : **À COMPLÉTER** (personnel).

## Annexes

- `TP1_Robotique/tp1_pose.m`
- `robot_RRR.slx` et `robot_RRR_traj.slx` : **À COMPLÉTER**
