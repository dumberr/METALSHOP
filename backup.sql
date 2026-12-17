--
-- PostgreSQL database dump
--

\restrict AOjCkyFxkRmqLgXrnLizFqYCc0K4hLshDro0t2joERtpyDEQqEoIfyt3AxIeUIA

-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.2

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: albume_trupa; Type: TABLE DATA; Schema: django; Owner: metalshop_user
--

INSERT INTO django.albume_trupa (id_trupa, nume_trupa, tara, an_infiintare, activa) VALUES (1, 'Metallica', 'SUA', 1981, true);
INSERT INTO django.albume_trupa (id_trupa, nume_trupa, tara, an_infiintare, activa) VALUES (2, 'Iron Maiden', 'UK', 1975, true);
INSERT INTO django.albume_trupa (id_trupa, nume_trupa, tara, an_infiintare, activa) VALUES (3, 'Black Sabbath', 'UK', 1968, false);
INSERT INTO django.albume_trupa (id_trupa, nume_trupa, tara, an_infiintare, activa) VALUES (4, 'Megadeth', 'SUA', 1983, true);
INSERT INTO django.albume_trupa (id_trupa, nume_trupa, tara, an_infiintare, activa) VALUES (5, 'Judas Priest', 'UK', 1969, true);
INSERT INTO django.albume_trupa (id_trupa, nume_trupa, tara, an_infiintare, activa) VALUES (6, 'Slipknot', 'US', 1995, true);


--
-- Name: albume_trupa_id_trupa_seq; Type: SEQUENCE SET; Schema: django; Owner: metalshop_user
--

SELECT pg_catalog.setval('django.albume_trupa_id_trupa_seq', 6, true);


--
-- PostgreSQL database dump complete
--

\unrestrict AOjCkyFxkRmqLgXrnLizFqYCc0K4hLshDro0t2joERtpyDEQqEoIfyt3AxIeUIA

--
-- PostgreSQL database dump
--

\restrict zBkRN0AUiYqJ9L7F7d5JQcBYibXaT3slncHY5KxqnGhvZIo4ykMOxJxbDeaR8Vi

-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.2

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: albume_casadiscuri; Type: TABLE DATA; Schema: django; Owner: metalshop_user
--

INSERT INTO django.albume_casadiscuri (id_casa, nume_label, tara_sediu, website) VALUES (1, 'Elektra Records', 'SUA', 'https://www.elektra.com/elektraentertainment');
INSERT INTO django.albume_casadiscuri (id_casa, nume_label, tara_sediu, website) VALUES (2, 'EMI', 'Regatul Unit', 'https://emirecords.com/');
INSERT INTO django.albume_casadiscuri (id_casa, nume_label, tara_sediu, website) VALUES (3, 'Vertigo Records', 'Regatul Unit', 'https://www.universalmusic.com/labels/global/');
INSERT INTO django.albume_casadiscuri (id_casa, nume_label, tara_sediu, website) VALUES (4, 'Capitol Records', 'SUA', 'https://www.capitolrecords.com/');
INSERT INTO django.albume_casadiscuri (id_casa, nume_label, tara_sediu, website) VALUES (5, 'Columbia Records', 'SUA', 'https://www.columbiarecords.com/');


--
-- Name: albume_casadiscuri_id_casa_seq; Type: SEQUENCE SET; Schema: django; Owner: metalshop_user
--

SELECT pg_catalog.setval('django.albume_casadiscuri_id_casa_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict zBkRN0AUiYqJ9L7F7d5JQcBYibXaT3slncHY5KxqnGhvZIo4ykMOxJxbDeaR8Vi

--
-- PostgreSQL database dump
--

\restrict JqF8Yd5gwLc8x4z6LQBZ5u8iQdGrFLZ2cZsqkgHWqnTuXM0s8z1PfhVrZJGxsvY

-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.2

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: albume_genmuzical; Type: TABLE DATA; Schema: django; Owner: metalshop_user
--

INSERT INTO django.albume_genmuzical (id_gen, nume_gen, descriere) VALUES (1, 'Thrash Metal', 'Metal caracterizat prin ritmuri rapide si riffuri agresive.');
INSERT INTO django.albume_genmuzical (id_gen, nume_gen, descriere) VALUES (2, 'Heavy Metal', 'Gen muzical cu chitare distorsionate si ritmuri puternice.');
INSERT INTO django.albume_genmuzical (id_gen, nume_gen, descriere) VALUES (3, 'Doom Metal', 'Subgen cu ritmuri lente si atmosfera apasatoare.');
INSERT INTO django.albume_genmuzical (id_gen, nume_gen, descriere) VALUES (4, 'Speed Metal', 'Subgen metal cu tempo rapid.');
INSERT INTO django.albume_genmuzical (id_gen, nume_gen, descriere) VALUES (5, 'Hard Rock', 'Rock cu chitare amplificate si ritmuri energice.');
INSERT INTO django.albume_genmuzical (id_gen, nume_gen, descriere) VALUES (6, 'NU Metal', 'NU Metal este un subgen al metalului alternativ, apărut la mijlocul anilor 1990 în SUA, care combină heavy metalul cu hip-hop, funk, muzică industrială și grunge');


--
-- Name: albume_genmuzical_id_gen_seq; Type: SEQUENCE SET; Schema: django; Owner: metalshop_user
--

SELECT pg_catalog.setval('django.albume_genmuzical_id_gen_seq', 6, true);


--
-- PostgreSQL database dump complete
--

\unrestrict JqF8Yd5gwLc8x4z6LQBZ5u8iQdGrFLZ2cZsqkgHWqnTuXM0s8z1PfhVrZJGxsvY

--
-- PostgreSQL database dump
--

\restrict zteOYDOhjGwH9qcK8dqRfchjDccYofRFwABNLnIxJoDQPPHbtMmuItiUQRUcg3E

-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.2

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: albume_album; Type: TABLE DATA; Schema: django; Owner: metalshop_user
--

INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (1, 'Master of Puppets', 1986, 89.90, 12, '2026-11-11 16:19:51.543651+02', '{"thrash metal",1986,clasic}', NULL, 1, 1);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (2, '...And Justice for All', 1988, 79.90, 10, '2026-11-11 16:19:51.553002+02', '{"thrash metal",1988,metallica}', NULL, 1, 1);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (3, 'The Number of the Beast', 1982, 69.90, 15, '2026-11-11 16:19:51.557319+02', '{"heavy metal",1982,clasic}', NULL, 2, 2);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (4, 'Powerslave', 1984, 74.90, 11, '2026-11-11 16:19:51.561161+02', '{"heavy metal",1984,"iron maiden"}', NULL, 2, 2);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (5, 'Paranoid', 1970, 64.90, 8, '2026-11-11 16:19:51.564726+02', '{"heavy metal","doom metal",1970}', NULL, 3, 3);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (7, 'Peace Sells... But Who''s Buying?', 1986, 72.90, 9, '2026-11-11 16:19:51.572464+02', '{"thrash metal",1986,megadeth}', NULL, 4, 4);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (8, 'Rust in Peace', 1990, 84.90, 14, '2026-11-11 16:19:51.577057+02', '{"thrash metal",1990,clasic}', NULL, 4, 4);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (9, 'British Steel', 1980, 65.90, 10, '2026-11-11 16:19:51.581107+02', '{"heavy metal",1980,"judas priest"}', NULL, 5, 5);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (10, 'Screaming for Vengeance', 1982, 70.90, 6, '2026-11-11 16:19:51.585234+02', '{"heavy metal",1982,"judas priest"}', NULL, 5, 5);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (11, 'Somewhere Back in Time: The Best of 1980–1989', 2008, 79.90, 10, '2026-11-11 16:34:28.225863+02', '{}', NULL, 2, 2);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (12, 'Piece of mind', 1983, 69.90, 10, '2026-11-11 16:36:16.84339+02', '{}', NULL, 2, 2);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (6, 'Master of Reality', 1971, 67.90, 0, '2026-11-11 16:19:51.568639+02', '{"doom metal",1971,clasic}', NULL, 3, 3);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (13, 'Megadeth', 2026, 69.99, 0, '2026-11-16 16:24:59.668526+02', '{}', 'albume/images.webp', 3, 4);
INSERT INTO django.albume_album (id_album, nume_album, an_lansare, pret, stoc, data_adaug, taguri, imagine, casa_discuri_id, trupa_id) VALUES (14, 'All Hope Is Gone', 2008, 89.99, 4, '2026-11-18 10:37:05.036804+02', '{"Rap Metal",2000s}', 'albume/s-l1600.webp', 5, 6);


--
-- Name: albume_album_id_album_seq; Type: SEQUENCE SET; Schema: django; Owner: metalshop_user
--

SELECT pg_catalog.setval('django.albume_album_id_album_seq', 14, true);


--
-- PostgreSQL database dump complete
--

\unrestrict zteOYDOhjGwH9qcK8dqRfchjDccYofRFwABNLnIxJoDQPPHbtMmuItiUQRUcg3E

--
-- PostgreSQL database dump
--

\restrict hnT3ChzvF9gCmH53ufTu9QRatbVuabt0PU1EfW2pzKMAEqu3Qwpgg8x7Tznayfc

-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.2

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: albume_album_genuri; Type: TABLE DATA; Schema: django; Owner: metalshop_user
--

INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (1, 1, 1);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (2, 1, 4);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (3, 2, 1);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (4, 3, 2);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (5, 4, 2);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (6, 5, 2);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (7, 5, 3);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (8, 6, 3);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (9, 7, 1);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (10, 8, 1);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (11, 8, 4);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (12, 9, 2);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (13, 9, 5);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (14, 10, 2);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (15, 11, 2);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (16, 12, 2);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (17, 13, 1);
INSERT INTO django.albume_album_genuri (id, album_id, genmuzical_id) VALUES (18, 14, 6);


--
-- Name: albume_album_genuri_id_seq; Type: SEQUENCE SET; Schema: django; Owner: metalshop_user
--

SELECT pg_catalog.setval('django.albume_album_genuri_id_seq', 18, true);


--
-- PostgreSQL database dump complete
--

\unrestrict hnT3ChzvF9gCmH53ufTu9QRatbVuabt0PU1EfW2pzKMAEqu3Qwpgg8x7Tznayfc

--
-- PostgreSQL database dump
--

\restrict pnOHvaxvea2dmeYiza8xHNFIIcr0GT7oYSUx3Fijp7tZHRgs9pbwacBv1n0vnPG

-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.2

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: albume_colectie; Type: TABLE DATA; Schema: django; Owner: metalshop_user
--

INSERT INTO django.albume_colectie (id_colectie, nume, descriere, tematica, sezon, procent_reducere, culoare, sigla) VALUES (1, 'Thrash Essentials', 'O selectie de albume importante pentru dezvoltarea thrash metalului.', 'Albume clasice de thrash metal', 'permanent', 10, '#A61C29', '');
INSERT INTO django.albume_colectie (id_colectie, nume, descriere, tematica, sezon, procent_reducere, culoare, sigla) VALUES (3, 'Radacinile Doom', 'Albume cu riffuri grele si influente timpurii de doom metal.', 'Albume influente pentru doom metal', 'toamna', 15, '#5D5170', '');
INSERT INTO django.albume_colectie (id_colectie, nume, descriere, tematica, sezon, procent_reducere, culoare, sigla) VALUES (4, 'Metal de Vara', 'Albume energice, potrivite pentru o colectie de vara.', 'Albume energice pentru vara', 'vara', 8, '#D16A29', '');
INSERT INTO django.albume_colectie (id_colectie, nume, descriere, tematica, sezon, procent_reducere, culoare, sigla) VALUES (5, 'Clasicele anilor ''80', 'O selectie de albume metal lansate in anii 1980.', 'Albume metal lansate in anii 1980', 'iarna', 12, '#2E6C7A', '');
INSERT INTO django.albume_colectie (id_colectie, nume, descriere, tematica, sezon, procent_reducere, culoare, sigla) VALUES (6, 'Test', '', 'test', 'iarna', 0, '#8B1E2D', '');
INSERT INTO django.albume_colectie (id_colectie, nume, descriere, tematica, sezon, procent_reducere, culoare, sigla) VALUES (2, 'Legende Heavy Metal', 'Albume clasice ale trupelor care au definit heavy metalul.', 'Albume reprezentative de heavy metal', 'permanent', 5, '#C17A19', 'colectii/despre.png');


--
-- Name: albume_colectie_id_colectie_seq; Type: SEQUENCE SET; Schema: django; Owner: metalshop_user
--

SELECT pg_catalog.setval('django.albume_colectie_id_colectie_seq', 6, true);


--
-- PostgreSQL database dump complete
--

\unrestrict pnOHvaxvea2dmeYiza8xHNFIIcr0GT7oYSUx3Fijp7tZHRgs9pbwacBv1n0vnPG

--
-- PostgreSQL database dump
--

\restrict njS8ogIatwHlDMa7CQxjHtGW1OjgvrMJtWQelLw9Eas7D5lumyi3GppQL2nPCCD

-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.2

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: albume_colectie_albume; Type: TABLE DATA; Schema: django; Owner: metalshop_user
--

INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (1, 1, 8);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (2, 1, 1);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (3, 1, 2);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (4, 2, 9);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (5, 2, 3);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (6, 2, 4);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (7, 3, 5);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (8, 3, 6);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (9, 4, 10);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (10, 4, 7);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (11, 5, 9);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (12, 5, 4);
INSERT INTO django.albume_colectie_albume (id, colectie_id, album_id) VALUES (13, 5, 1);


--
-- Name: albume_colectie_albume_id_seq; Type: SEQUENCE SET; Schema: django; Owner: metalshop_user
--

SELECT pg_catalog.setval('django.albume_colectie_albume_id_seq', 13, true);


--
-- PostgreSQL database dump complete
--

\unrestrict njS8ogIatwHlDMa7CQxjHtGW1OjgvrMJtWQelLw9Eas7D5lumyi3GppQL2nPCCD

--
-- PostgreSQL database dump
--

\restrict pV9L7ZaFOVdjsvkKLyoWVUhifxnoZvZN1rg7OAiKOjIaFbveXv5l6tSG5bhDJNh

-- Dumped from database version 18.2
-- Dumped by pg_dump version 18.2

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: albume_piesaalbum; Type: TABLE DATA; Schema: django; Owner: metalshop_user
--

INSERT INTO django.albume_piesaalbum (id_piesa, nr_piesa, titlu_piesa, durata_secunde, este_bonus, album_id) VALUES (1, 1, 'Battery', 312, false, 1);
INSERT INTO django.albume_piesaalbum (id_piesa, nr_piesa, titlu_piesa, durata_secunde, este_bonus, album_id) VALUES (2, 2, 'Master of Puppets', 515, false, 1);
INSERT INTO django.albume_piesaalbum (id_piesa, nr_piesa, titlu_piesa, durata_secunde, este_bonus, album_id) VALUES (3, 3, 'The Thing That Should Not Be', 396, false, 1);
INSERT INTO django.albume_piesaalbum (id_piesa, nr_piesa, titlu_piesa, durata_secunde, este_bonus, album_id) VALUES (4, 4, 'Welcome Home (Sanitarium)', 387, false, 1);
INSERT INTO django.albume_piesaalbum (id_piesa, nr_piesa, titlu_piesa, durata_secunde, este_bonus, album_id) VALUES (5, 5, 'Disposable Heroes', 496, false, 1);
INSERT INTO django.albume_piesaalbum (id_piesa, nr_piesa, titlu_piesa, durata_secunde, este_bonus, album_id) VALUES (6, 5, 'The Trooper', 250, false, 12);
INSERT INTO django.albume_piesaalbum (id_piesa, nr_piesa, titlu_piesa, durata_secunde, este_bonus, album_id) VALUES (7, 3, 'The Trooper', 250, false, 11);


--
-- Name: albume_piesaalbum_id_piesa_seq; Type: SEQUENCE SET; Schema: django; Owner: metalshop_user
--

SELECT pg_catalog.setval('django.albume_piesaalbum_id_piesa_seq', 7, true);


--
-- PostgreSQL database dump complete
--

\unrestrict pV9L7ZaFOVdjsvkKLyoWVUhifxnoZvZN1rg7OAiKOjIaFbveXv5l6tSG5bhDJNh

