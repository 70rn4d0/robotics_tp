%% TP1 - Partie 1 : Pose et transformations
clear; clc; format short g;
% Rotations elementaires (angles en radians, sens trigonometrique direct)
Rz = @(t) [cos(t) -sin(t) 0; sin(t) cos(t) 0; 0 0 1];
Rx = @(t) [1 0 0; 0 cos(t) -sin(t); 0 sin(t) cos(t)];
Ry = @(t) [cos(t) 0 sin(t); 0 1 0; -sin(t) 0 cos(t)];

%% Q1.2 : proprietes de SO(3)
R = Rz(pi/4);
fprintf('--- Q1.2 ---\n');
fprintf('norm(R''R - I)       = %.3g\n', norm(R'*R - eye(3)));      % colonnes orthonormees
fprintf('det(R)              = %.15g\n', det(R));                   % +1 : pas de symetrie miroir
fprintf('norm(Rz(-t) - R'')   = %.3g\n', norm(Rz(-pi/4) - R'));     % inverse = transposee
fprintf('norm(Ry(pi/2)-ref)  = %.3g\n', norm(Ry(pi/2) - [0 0 1; 0 1 0; -1 0 0]));

%% Q1.4 : composition
R  = Rz(pi/3)*Ry(pi/6);     % 2e rotation dans le repere courant : post-multiplication
Rp = Ry(pi/6)*Rz(pi/3);     % 2e rotation dans le repere fixe    : pre-multiplication
fprintf('\n--- Q1.4 ---\n');
R, Rp
fprintf('orthogonalite : %.3g (R), %.3g (Rp)\n', norm(R'*R-eye(3)), norm(Rp'*Rp-eye(3)));
fprintf('determinants  : %.15g (R), %.15g (Rp)\n', det(R), det(Rp));
fprintf('norm(R - Rp, fro) = %.4f  -> matrices differentes\n', norm(R - Rp, 'fro'));

%% Q1.5 : non-commutativite et effet sur un vecteur
RA = Rx(pi/4)*Ry(pi/6);
RB = Ry(pi/6)*Rx(pi/4);
v = [1; 0; 0];
a = RA*v;
b = RB*v;
ang = acosd(dot(a,b)/(norm(a)*norm(b)));
fprintf('\n--- Q1.5 ---\n');
fprintf('norm(RA - RB, fro) = %.4f\n', norm(RA - RB, 'fro'));
fprintf('a = [%.4f %.4f %.4f]\n', a);
fprintf('b = [%.4f %.4f %.4f]\n', b);
fprintf('angle(a,b) = %.2f deg\n', ang);

%% Q1.7 : aller-retour RPY
rpy0 = [20 -40 110];                        % phi, theta, psi en degres
phi = deg2rad(rpy0(1)); theta = deg2rad(rpy0(2)); psi = deg2rad(rpy0(3));
R = Rz(psi)*Ry(theta)*Rx(phi);
theta2 = atan2(-R(3,1), sqrt(R(3,2)^2 + R(3,3)^2));   % racine >= 0 : theta dans [-90, 90] deg
phi2   = atan2(R(3,2), R(3,3));
psi2   = atan2(R(2,1), R(1,1));
rpy1 = rad2deg([phi2 theta2 psi2]);
fprintf('\n--- Q1.7 ---\n');
fprintf('RPY retrouves = [%.4f %.4f %.4f] deg, ecart = %.3g deg\n', rpy1, norm(rpy1 - rpy0));

%% Q1.8 : aller-retour ZYZ
zyz0 = [30 60 -45];                         % alpha, beta, gamma en degres
alpha = deg2rad(zyz0(1)); beta = deg2rad(zyz0(2)); gamma = deg2rad(zyz0(3));
R = Rz(alpha)*Ry(beta)*Rz(gamma);
beta2  = atan2(sqrt(R(1,3)^2 + R(2,3)^2), R(3,3));    % racine >= 0 : beta dans [0, 180] deg
alpha2 = atan2(R(2,3), R(1,3));
gamma2 = atan2(R(3,2), -R(3,1));
R2 = Rz(alpha2)*Ry(beta2)*Rz(gamma2);
fprintf('\n--- Q1.8 ---\n');
fprintf('ZYZ retrouves = [%.4f %.4f %.4f] deg\n', rad2deg([alpha2 beta2 gamma2]));
fprintf('norm(R - R2) = %.3g\n', norm(R - R2));

%% Q1.9 : singularite RPY
R = [0 0 1; 0 1 0; -1 0 0];                 % = Ry(pi/2)
fprintf('\n--- Q1.9 ---\n');
for d = [30 60]                             % phi = psi = d : meme matrice a chaque fois
    M = Rz(deg2rad(d))*Ry(pi/2)*Rx(deg2rad(d));
    fprintf('phi = psi = %d deg : norm(M - R) = %.3g\n', d, norm(M - R));
end
theta = atan2(-R(3,1), sqrt(R(3,2)^2 + R(3,3)^2));
phi   = atan2(R(3,2), R(3,3));              % atan2(0,0) : indetermine, MATLAB renvoie 0
psi   = atan2(R(2,1), R(1,1));              % idem
fprintf('formules atan2 : phi = %g, theta = %g, psi = %g deg\n', rad2deg([phi theta psi]));

%% Q1.10 : inverse d'une transformation homogene
Tbe = [Rz(pi/2) [0.25; 0.15; 0.40]; 0 0 0 1];
R = Tbe(1:3,1:3); t = Tbe(1:3,4);
Ti = [R' -R'*t; 0 0 0 1];
fprintf('\n--- Q1.10 ---\n');
Ti
fprintf('norm(Ti - inv(Tbe)) = %.3g\n', norm(Ti - inv(Tbe)));
fprintf('norm(Tbe*Ti - I4)   = %.3g\n', norm(Tbe*Ti - eye(4)));

%% Q1.11 : lecture de la pose
t = Tbe(1:3,4);
R = Tbe(1:3,1:3);
theta = atan2(-R(3,1), sqrt(R(3,2)^2 + R(3,3)^2));
phi   = atan2(R(3,2), R(3,3));
psi   = atan2(R(2,1), R(1,1));
fprintf('\n--- Q1.11 ---\n');
fprintf('t = [%.2f %.2f %.2f] m, RPY = [%g %g %g] deg\n', t, rad2deg([phi theta psi]));

%% Q1.12 : rotation autour de la base ou de l'outil
Trot = blkdiag(Ry(pi/6), 1);
Tp  = Trot*Tbe;                             % axe y de la base  : pre-multiplication
Tpp = Tbe*Trot;                             % axe y de l'outil  : post-multiplication
fprintf('\n--- Q1.12 ---\n');
fprintf('position (base)  = [%.4f %.4f %.4f] m\n', Tp(1:3,4));
fprintf('position (outil) = [%.4f %.4f %.4f] m\n', Tpp(1:3,4));

%% Q1.13 : changement de repere
P = [0.05; 0; 0.10];                        % exprime dans l'outil
Q = [0.30; 0.15; 0.40];                     % exprime dans la base
Pb = Tbe*[P; 1];
Qe = Ti*[Q; 1];
fprintf('\n--- Q1.13 ---\n');
fprintf('P dans la base  = [%.4f %.4f %.4f] m\n', Pb(1:3));
fprintf('Q dans l''outil  = [%.4f %.4f %.4f] m\n', Qe(1:3));

%% Q1.14 : synthese, pose d'une camera et visee d'une cible
Tec = [Rx(pi/2) [0; 0; 0.12]; 0 0 0 1];     % translation le long de z_e puis rotation autour de x_e
Tbc = Tbe*Tec;
R = Tbc(1:3,1:3); t = Tbc(1:3,4);
theta = atan2(-R(3,1), sqrt(R(3,2)^2 + R(3,3)^2));
phi   = atan2(R(3,2), R(3,3));
psi   = atan2(R(2,1), R(1,1));
M  = [0.55; 0.15; 0.52];                    % cible, dans la base
Mc = [R' -R'*t; 0 0 0 1]*[M; 1];            % cible, dans la camera
fprintf('\n--- Q1.14 ---\n');
Tbc_arrondi = round(Tbc*1e4)/1e4
fprintf('RPY camera = [%g %g %g] deg, cos(theta) = %g\n', rad2deg([phi theta psi]), cos(theta));
fprintf('cible dans la camera = [%.4f %.4f %.4f] m\n', Mc(1:3));
fprintf('distance a l''axe optique = %.3g m, profondeur = %.4f m\n', norm(Mc(1:2)), Mc(3));
