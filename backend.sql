

--Creation des tables 
--Creation de la table 'Admin'
CREATE TABLE IF NOT EXISTS Admin(
		id_admin BIGSERIAL,
		nom VARCHAR(255),
		prenom VARCHAR(255),
		email VARCHAR(255),
		password VARCHAR(255),
		PRIMARY KEY(id_admin)
		);

--Insertion d'administrateur
 INSERT INTO Admin(nom, prenom, email, password) VALUES 
		('Beta', 'Alpha', 'alpha.beta@example.com', 'passAlpha123'),
		('Gamma', 'Delta', 'delta.gamma@example.com', 'passDelta456'),
		('Sigma', 'Omega', 'omega.sigma@example.com', 'passSigma789'),
		('Lambda', 'Epsilon', 'epsilon.lambda@example.com', 'passLambda321'),
		('Zeta', 'Theta', 'theta.zeta@example.com', 'passZeta007');

		
--Creation de la table 'Client'

CREATE TABLE IF NOT EXISTS Clients(
		id_client BIGSERIAL ,
		nom Varchar(255) NOT NULL,
		prenom VARCHAR(255) NOT NULL,
		dateNaissance DATE DEFAULT CURRENT_DATE ,
		LieuNaissance VARCHAR(255) NOT NULL,
		contact INT NOT NULL,
		email VARCHAR(255),
		paysResidence VARCHAR(255) NOT NULL,
		villeResidence VARCHAR(255) NOT NULL,
		photoIdentite VARCHAR(255) NOT NULL,
		carteIdentite VARCHAR(255) NOT NULL,
		DateInscription TIMESTAMP DEFAULT CURRENT_DATE,
		date_naissance TIMESTAMP DEFAULT CURRENT_DATE,
		PRIMARY KEY(id_client)
);

--INSERTIONS DE CLIENTS
INSERT INTO Clients (
    nom, prenom, dateNaissance, LieuNaissance, contact, email,
    paysResidence, villeResidence, photoIdentite, carteIdentite
)
VALUES
('Diallo', 'Amidou', '1995-06-15', 'Ouagadougou', 702345678, 'amidou.diallo@email.com', 'Burkina Faso', 'Ouagadougou', 'amidou.jpg', 'ci_amidou.jpg'),
('Ouédraogo', 'Fatou', '1992-03-21', 'Kaya', 702112233, 'fatou.ouedraogo@email.com', 'Burkina Faso', 'Kaya', 'fatou.jpg', 'ci_fatou.jpg'),
('Kaboré', 'Ali', '1990-10-05', 'Bobo-Dioulasso', 702987654, 'ali.kabore@email.com', 'Burkina Faso', 'Bobo-Dioulasso', 'ali.jpg', 'ci_ali.jpg'),
('Sawadogo', 'Mariam', '1998-01-30', 'Tenkodogo', 702667788, 'mariam.sawadogo@email.com', 'Burkina Faso', 'Tenkodogo', 'mariam.jpg', 'ci_mariam.jpg'),
('Nikiéma', 'Yacouba', '1996-08-09', 'Koudougou', 702334455, 'yacouba.nikiema@email.com', 'Burkina Faso', 'Koudougou', 'yacouba.jpg', 'ci_yacouba.jpg'),
('Ilboudo', 'Salimata', '1993-07-12', 'Ouahigouya', 702556677, 'salimata.ilboudo@email.com', 'Burkina Faso', 'Ouahigouya', 'salimata.jpg', 'ci_salimata.jpg'),
('Zongo', 'Fanta', '1994-12-01', 'Dédougou', 702443322, 'fanta.zongo@email.com', 'Burkina Faso', 'Dédougou', 'fanta.jpg', 'ci_fanta.jpg'),
('Bationo', 'Ismael', '1991-04-17', 'Gaoua', 702998877, 'ismael.bationo@email.com', 'Burkina Faso', 'Gaoua', 'ismael.jpg', 'ci_ismael.jpg'),
('Tapsoba', 'Aïcha', '1999-11-23', 'Fada', 702221144, 'aicha.tapsoba@email.com', 'Burkina Faso', 'Fada', 'aicha.jpg', 'ci_aicha.jpg'),
('Sanou', 'Abdoulaye', '1997-02-28', 'Banfora', 702110099, 'abdoulaye.sanou@email.com', 'Burkina Faso', 'Banfora', 'abdoulaye.jpg', 'ci_abdoulaye.jpg');

--Creation de la table 'Compagnie'

CREATE TABLE IF NOT EXISTS compagnie (
		id_comp BIGSERIAL,
		nom VARCHAR(255) NOT NULL,
		Directeur_now VARCHAR(255) NOT NULL,
		createur VARCHAR(255) NOT NULL,
		nombrePersonnelle INT NOT NULL ,
		capacite INT NOT NULL,
		adresse VARCHAR(255) NOT NULL,
		annexe BOOLEAN DEFAULT TRUE,
		contact INT NOT NULL,
		email VARCHAR(255) NOT NULL,
		compte INT NOT NULL,
		password VARCHAR(255) NOT NULL,
		PRIMARY KEY(id_comp)
		

);

--Insertion de 10 compagnie

INSERT INTO compagnie (
    nom, prenom, Directeur_now, createur,
    nombrePersonnelle, capacite, adresse, annexe,
    contact, email, compte, password
)
VALUES
('Transport Faso', 'Alain', 'Alain Zongo', 'Amidou Diallo', 50, 100, 'Ouaga 2000, Ouagadougou', TRUE, 701234567, 'contact@transportfaso.com', 100000, 'pwd123'),
('Afrique Mobilité', 'Fatou', 'Fatou Ouédraogo', 'Koumba Traoré', 40, 80, 'Kossodo, Ouagadougou', TRUE, 701112233, 'info@afriquemobilite.com', 120000, 'pwd234'),
('Bobo Transit', 'Issa', 'Issa Sanou', 'Adama Kaboré', 30, 60, 'Secteur 21, Bobo', TRUE, 709876543, 'contact@bobotransit.com', 95000, 'pwd345'),
('TGV Express', 'Salif', 'Salif Sawadogo', 'Yacouba Ilboudo', 60, 120, 'Gounghin, Ouaga', TRUE, 707856341, 'tgv@express.com', 150000, 'pwd456'),
('Rapide Faso', 'Mariam', 'Mariam Nikiéma', 'Aïcha Zongo', 35, 70, 'Zone 1, Ouaga', TRUE, 708887766, 'rapide@faso.com', 130000, 'pwd567'),
('Wend Transport', 'Ali', 'Ali Nikiéma', 'Moussa Compaoré', 25, 50, 'Tanghin, Ouaga', TRUE, 701998877, 'wend@transport.com', 110000, 'pwd678'),
('Savana Bus', 'Rokia', 'Rokia Nabaloum', 'Awa Barry', 45, 90, 'Samandin, Ouaga', TRUE, 706543210, 'savana@bus.com', 118000, 'pwd789'),
('TransBurkina', 'Adama', 'Adama Sawadogo', 'Issouf Tapsoba', 20, 40, 'Karpala, Ouaga', TRUE, 701121314, 'trans@burkina.com', 102000, 'pwd890'),
('Gold Transport', 'Aïcha', 'Aïcha Kabore', 'Salimata Ouattara', 38, 85, 'Boulmiougou, Ouaga', TRUE, 709998877, 'gold@transport.com', 134000, 'pwd901'),
('Soleil Voyages', 'Fanta', 'Fanta Coulibaly', 'Seydou Zongo', 42, 95, 'Zone du bois, Ouaga', TRUE, 702223344, 'soleil@voyages.com', 125000, 'pwd012');


--Creation de la table Bus

CREATE TABLE IF NOT EXISTS bus(
		id_bus BIGSERIAL,
		numero_bus INT NOT NULL,
		capacite INT NOT NULL,
		id_comp INT,
		PRIMARY KEY(id_bus),
		FOREIGN KEY(id_comp) REFERENCES compagnie(id_comp)
);

--Insertion de 10 bus 
INSERT INTO bus (numero_bus, capacite, id_comp)
VALUES
(1001, 60, 1),
(1002, 50, 1),
(2001, 70, 2),
(3001, 45, 3),
(4001, 60, 4),
(5001, 40, 5),
(6001, 65, 6),
(7001, 55, 7),
(8001, 75, 8),
(9001, 60, 9);



--Creation de la table Service 

CREATE TABLE IF NOT EXISTS service(
		id_serv BIGSERIAL,
		nom_serv VARCHAR(255) NOT NULL,
		cout_serv INT NOT NULL,
		id_comp INT NOT NULL,
		id_bus INT NOT NULL,
		date_dep DATE NOT NULL,
		date_arr DATE NOT NULL,
		Heure_dep TIME NOT NULL,
		Heure_arr TIME NOT NULL,
		Lieu_dep VARCHAR(255) NOT NULL,
		Lieu_arr VARCHAR(255) NOT NULL,
		partie BOOLEAN DEFAULT FALSE,
		PRIMARY KEY(id_serv),
		CONSTRAINT fk_compagnie FOREIGN KEY(id_comp) REFERENCES compagnie(id_comp),
		CONSTRAINT fk_bus FOREIGN KEY(id_bus) REFERENCES bus(id_bus)
		
		
);

--Insertion des services 
INSERT INTO service (
    nom_serv, cout_serv, id_comp, id_bus,
    date_dep, date_arr, Heure_dep, Heure_arr,
    Lieu_dep, Lieu_arr, partie
)
VALUES
('Ouaga-Bobo Express', 5000, 1, 1, '2025-08-01', '2025-08-01', '08:00', '12:00', 'Ouagadougou', 'Bobo-Dioulasso', TRUE),
('Bobo-Ouaga Retour', 5000, 1, 2, '2025-08-02', '2025-08-02', '14:00', '18:00', 'Bobo-Dioulasso', 'Ouagadougou', FALSE),
('Ouaga-Kaya', 4000, 2, 3, '2025-08-03', '2025-08-03', '09:00', '11:30', 'Ouagadougou', 'Kaya', FALSE),
('Kaya-Ouaga', 4000, 2, 4, '2025-08-04', '2025-08-04', '15:00', '17:30', 'Kaya', 'Ouagadougou', TRUE),
('Ouaga-Gaoua', 6500, 3, 5, '2025-08-01', '2025-08-01', '07:00', '13:00', 'Ouagadougou', 'Gaoua', TRUE),
('Gaoua-Ouaga', 6500, 3, 6, '2025-08-02', '2025-08-02', '14:00', '20:00', 'Gaoua', 'Ouagadougou', FALSE),
('Ouaga-Dédougou', 5500, 4, 7, '2025-08-05', '2025-08-05', '06:30', '11:30', 'Ouagadougou', 'Dédougou', TRUE),
('Dédougou-Ouaga', 5500, 4, 8, '2025-08-06', '2025-08-06', '13:30', '18:30', 'Dédougou', 'Ouagadougou', FALSE),
('Ouaga-Fada', 4500, 5, 9, '2025-08-07', '2025-08-07', '07:30', '11:00', 'Ouagadougou', 'Fada', FALSE),
('Fada-Ouaga', 4500, 5, 10, '2025-08-08', '2025-08-08', '15:00', '18:30', 'Fada', 'Ouagadougou', TRUE);

--Creation de la table Payement

CREATE TABLE IF NOT EXISTS payement(
		id_pay BIGSERIAL,
		montant INT NOT NULL,
		mode_de_payement VARCHAR(255) NOT NULL,
		id_client INT NOT NULL,
		id_serv INT NOT NULL,
		validation BOOLEAN DEFAULT false,
		dateHeure TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
		PRIMARY KEY(id_pay),
		CONSTRAINT fk_Client FOREIGN KEY(id_client) REFERENCES clients(id_client), 
		CONSTRAINT fk_service FOREIGN KEY(id_serv) REFERENCES service(id_serv)
		

);

--Insertion de 10 payements
INSERT INTO payement (
    montant, mode_de_payement, id_client, id_serv, validation, dateHeure
)
VALUES
(5000, 'Mobile Money', 1, 1, TRUE, '2025-08-01 08:05:00'),
(5000, 'Cash', 2, 2, FALSE, '2025-08-01 09:00:00'),
(4000, 'Orange Money', 3, 3, TRUE, '2025-08-01 09:30:00'),
(4000, 'Cash', 4, 4, FALSE, '2025-08-01 10:00:00'),
(6500, 'Wave', 5, 5, TRUE, '2025-08-01 11:00:00'),
(6500, 'Mobile Money', 6, 6, FALSE, '2025-08-01 11:30:00'),
(5500, 'Orange Money', 7, 7, TRUE, '2025-08-01 12:00:00'),
(5500, 'Cash', 8, 8, FALSE, '2025-08-01 13:00:00'),
(4500, 'Mobile Money', 9, 9, TRUE, '2025-08-01 14:00:00'),
(4500, 'Cash', 10, 10, FALSE, '2025-08-01 15:00:00');


--Creation de la table 'facture'

CREATE TABLE IF NOT EXISTS facture(
		id_fact BIGSERIAL,
		id_pay INT NOT NULL,
		PRIMARY KEY(id_fact),
		CONSTRAINT fk_payement FOREIGN KEY(id_pay) REFERENCES Payement(id_pay)
		
);

--Insertion de facture
INSERT INTO facture (id_pay)
VALUES
(1),
(2),
(3),
(4),
(5),
(6),
(7),
(8),
(9),
(10);


--Creation de la table reservation

CREATE TABLE IF NOT EXISTS reservation(
		id_reserv BIGSERIAL,
		id_client INT NOT NULL,
		id_serv INT NOT NULL,
		dateHeure TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
		PRIMARY KEY(id_reserv),
		CONSTRAINT fk_client FOREIGN KEY(id_client) REFERENCES clients(id_client),
		CONSTRAINT fk_serv FOREIGN KEY(id_serv) REFERENCES service(id_serv)
		
		);

--insertion de 10 reservations
INSERT INTO reservation (id_client, id_serv)
VALUES 
(1, 1),
(2, 2),
(3, 3),
(4, 4),
(5, 5),
(6, 6),
(7, 7),
(8, 8),
(9, 9),
(10, 10);

		
		
			







