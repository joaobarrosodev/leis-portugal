"""Limpeza de nomes, contactos e identificadores nas decisões recolhidas (sem spaCy: entidades dadas à mão)."""

from __future__ import annotations

import json
from pathlib import Path

from leis_portugal.cli import main
from leis_portugal.services.anonimizacao import PublicNames, anonymize, initials, list_entities, remove_identifiers


def spans(text: str, *names: str) -> list[tuple[int, int, str]]:
    """As entidades PER como o spaCy as daria: a primeira ocorrência de cada nome."""
    found = []
    for name in names:
        start = text.index(name)
        found.append((start, start + len(name), name))
    return found


def test_iniciais():
    assert initials("João Vargas") == "J... V..."
    assert initials("Maria da Conceição") == "M... C..."
    assert initials("CC Mota") == "CC M..."


def test_regra_dos_papeis_sem_ner():
    text = "Recorre o arguido Carlos Manuel Dias Santos do despacho. Depôs a testemunha Joaquim Branco."
    clean, replacements = anonymize(text)
    assert "Carlos" not in clean and "Branco" not in clean
    assert "o arguido C... M... D... S... do despacho" in clean
    assert {item.kind for item in replacements} == {"papel"}


def test_palavras_depois_do_papel_que_nao_sao_nomes():
    text = "A ré Neste caso não contestou. O autor Foi notificado. A ré Casa Pia de Lisboa contestou."
    clean, replacements = anonymize(text)
    assert clean == text
    assert replacements == []


def test_nome_de_uma_palavra_so_no_sitio_do_papel():
    text = "Depôs a testemunha Maria. Lisboa, 3 de maio de 2020. Maria Amélia Ribeiro (Relatora)"
    clean, _ = anonymize(text)
    assert "a testemunha M..." in clean
    assert "Maria Amélia Ribeiro" in clean


def test_ner_tira_partes_e_mantem_autores_e_juizes():
    text = (
        "Através de David Moura, os arguidos exigiram testes. Como ensina Antunes Varela, in Das Obrigações, p. 12, "
        "e a Desembargadora Ana Paula Boularot decidiu. " + "x" * 800 + " Évora, 30 de junho de 2026. Henrique Pavão"
    )
    entities = spans(text, "David Moura", "Antunes Varela", "Ana Paula Boularot", "Henrique Pavão")
    clean, replacements = anonymize(text, entities=entities)
    assert "David Moura" not in clean and "D... M..." in clean
    assert "Antunes Varela" in clean  # autor citado: obra a seguir
    assert "Ana Paula Boularot" in clean  # juíza: cargo antes
    assert "Henrique Pavão" in clean  # assinatura no fim
    assert [item.original for item in replacements] == ["David Moura"]


def test_nomes_publicos_e_relator():
    text = "No acórdão de Abrantes Geraldes e no de Maria Graça Trigo, o relator Rui Machado e Silva."
    entities = spans(text, "Abrantes Geraldes", "Maria Graça Trigo", "Rui Machado e Silva")
    public = PublicNames.from_counts({"Abrantes Geraldes": {"1", "2", "3"}, "Maria Graça Trigo": {"1"}}, minimum=3)
    clean, _ = anonymize(text, entities=entities, public=public, keep=["Rui Machado e Silva"])
    assert "Abrantes Geraldes" in clean  # em 3 processos: público
    assert "Maria Graça Trigo" not in clean  # num só processo: retira-se
    assert "Rui Machado e Silva" in clean


def test_apelido_depois_de_pseudonimo():
    text = "Nas declarações da testemunha CC Mota, registadas no sistema."
    clean, _ = anonymize(text, entities=spans(text, "CC Mota"))
    assert "Mota" not in clean and "CC M..." in clean


def test_identificadores():
    text = (
        "O NIF 123 456 789 e o NISS 12345678901, cartão de cidadão 12345678 9 ZZ1, telefone 244767853 e "
        "+351 912 345 678, correio aa@exemplo.pt, IBAN PT50 0002 0123 1234 5678 9015 4, matrícula 12-AB-34, "
        "morada na Rua Cónego Barreiros, n.º 270, 4000-123 Porto. O arguido, residente no Vale do Barreiro, n.º 20, "
        "Soutocico, Arrabal, Leiria, imputando-se-lhe o crime. Era residente em França.\nFoi ouvido. O art. 21.º, n.º 1, do DL 72/2008 de 16 de abril."
    )
    clean, found = remove_identifiers(text)
    kinds = {kind for kind, _ in found}
    assert {"nif", "niss", "cartao_cidadao", "telefone", "email", "iban", "matricula", "morada", "codigo_postal", "residencia"} <= kinds
    for value in ("123 456 789", "12345678901", "244767853", "912 345 678", "aa@exemplo.pt", "12-AB-34", "Cónego", "4000-123"):
        assert value not in clean
    assert "O NIF ..." in clean and "na Rua ..." in clean
    assert "residente no ..., imputando-se-lhe" in clean and "Soutocico" not in clean
    assert "residente em França.\nFoi ouvido" in clean
    assert "art. 21.º, n.º 1, do DL 72/2008 de 16 de abril" in clean  # a lei fica


def test_estrada_sem_numero_nao_e_morada():
    text = "Na Estrada Nacional, o condutor é punido com prisão até 3 anos."
    assert remove_identifiers(text)[0] == text


def test_comando_sem_ner(tmp_path):
    entrada = tmp_path / "dgsi"
    entrada.mkdir()
    record = {
        "id": "pt:dgsi:jtre:1",
        "processo": "1/26",
        "relator": "Henrique Pavão",
        "sumario": "I - Sumário.",
        "texto": "O arguido João Vargas, telefone 963938647, recorreu.",
        "outros_campos": {"Objecto": "Despacho contra a executada Rosa Martins."},
    }
    (entrada / "jtre.jsonl").write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
    (entrada / "jtre.falhas.jsonl").write_text("{}\n", encoding="utf-8")
    saida = tmp_path / "limpo"
    assert main(["anonimizar", "--entrada", str(entrada), "--saida", str(saida), "--sem-ner"]) == 0
    clean = json.loads((saida / "jtre.jsonl").read_text(encoding="utf-8"))
    assert clean["texto"] == "O arguido J... V..., telefone ..., recorreu."
    assert clean["outros_campos"]["Objecto"] == "Despacho contra a executada R... M...."
    assert clean["anonimizacao"] == {"ner": False, "substituicoes": 3}
    log = json.loads((saida / "substituicoes.jsonl").read_text(encoding="utf-8"))
    assert {item["original"] for item in log["substituicoes"]} == {"João Vargas", "963938647", "Rosa Martins"}


def test_apelido_solto_depois_do_nome_completo():
    text = (
        "A testemunha António Alface ouviu a conversa. Alface disse que o arguido mentiu. "
        "Como escrevem Pires de Lima e Antunes Varela, o regime é outro."
    )
    public = PublicNames({"Pires De Lima", "Antunes Varela"})
    clean, _ = anonymize(text, entities=spans(text, "Pires de Lima", "Antunes Varela"), public=public)
    assert "Alface" not in clean
    assert "A... A... ouviu" in clean and "A... disse" in clean
    assert "Pires de Lima e Antunes Varela" in clean


def test_nome_proprio_ao_lado_de_pseudonimo():
    clean, _ = anonymize("Os referidos José e GG parcelaram o prédio; depois AA e Maria venderam-no.")
    assert clean == "Os referidos J... e GG parcelaram o prédio; depois AA e M... venderam-no."


def test_nome_curto_so_e_publico_se_for_o_mesmo():
    public = PublicNames()
    for name in ("Luís Filipe Sousa", "António Santos Abrantes Geraldes", "Conselheiro Sebastião Póvoas"):
        public.add(name)
    assert "Abrantes Geraldes" in public
    assert "Sebastião Póvoas" in public
    assert "Filipe Sousa" not in public  # outra pessoa pode chamar-se assim
    assert "José António" not in PublicNames.from_counts({"José António": {"1", "2", "3", "4"}})


def test_nome_proprio_sozinho():
    text = (
        "O autor intentou a ação contra José, pedindo a condenação. O réu cedeu a Rosa a exploração. "
        "Como refere José Lebre de Freitas, e SIMAS SANTOS, Manuel, in Recursos Penais, e Abrantes Geraldes, António, o Teatro São Carlos fica. "
        "A Clara decide; é clara a lei."
    )
    clean, _ = anonymize(text, public=PublicNames({"José Lebre De Freitas"}))
    assert "contra J..., pedindo" in clean and "cedeu a R... a exploração" in clean
    assert "Geraldes, António" in clean and "José Lebre de Freitas" in clean and "SIMAS SANTOS, Manuel" in clean and "São Carlos" in clean
    assert "A Clara decide" in clean  # «clara» também é palavra comum neste texto


def test_nome_de_uma_palavra_que_o_ner_da_como_pessoa():
    text = "Regulou-se o poder paternal do filho Dany, nascido em 1989. Dany vive com a mãe; a autora TERESA … herdou."
    clean, _ = anonymize(text, entities=spans(text, "Dany"))
    assert "Dany" not in clean and "TERESA" not in clean


def test_imei_e_conta():
    clean, found = remove_identifiers('Telemóvel com IMEI "356755031918526" e a conta bancária n.º 28297600190 do réu.')
    assert "356755031918526" not in clean and "28297600190" not in clean
    assert "IMEI" in clean and "conta bancária n.º ..." in clean


def test_lista_de_nomes_em_qualquer_sitio():
    text = "Ficou provado que Joaquim Ferreira Leite entregou o dinheiro. Depois, Maria da Conceição Rosa assinou."
    clean, _ = anonymize(text)
    assert clean == "Ficou provado que J... F... L... entregou o dinheiro. Depois, M... C... R... assinou."


def test_outros_identificadores():
    text = (
        "Utente n.º 123456789, carta de condução n.º L-1234567 1, nascido a 11 de Abril de 1989 e o irmão nascido em "
        "03/05/1990; acedeu do IP 192.168.10.20. O prédio inscrito na matriz predial urbana da freguesia de X sob o "
        "artigo 1234 e descrito na Conservatória do Registo Predial de Y sob o n.º 567/19980101; o artigo rústico 89. "
        "Beneficiário n.º 11223344556, número mecanográfico 4521, licença de uso e porte de arma n.º C12345/2010. "
        "Nos termos do artigo 1305.º do Código Civil e do artigo 21.º, n.º 1."
    )
    clean, found = remove_identifiers(text)
    for value in (
        "123456789",
        "1234567",
        "Abril de 1989",
        "03/05/1990",
        "192.168.10.20",
        "1234 e",
        "567/19980101",
        "rústico 89",
        "11223344556",
        "4521",
        "C12345/2010",
    ):
        assert value not in clean, value
    assert "artigo 1305.º do Código Civil e do artigo 21.º, n.º 1." in clean
    assert "nascido a ..." in clean


def test_restos_de_nomes_e_cargos():
    text = (
        "Nomeados: A... J... S... de Abreu Sepúlveda Monteiro e 'Manuel dos\nSantos Alves. "
        "Disse o Sr. Assessor do Desporto Prof. Jaime Sousa que sim; esteve o Senhor doutor Amândio Veiga."
    )
    clean, _ = anonymize(text, entities=list_entities(text))
    for word in ("Sepúlveda", "Santos Alves", "Sousa", "Veiga"):
        assert word not in clean, word


def test_telefones_numa_lista_separada_por_virgulas():
    from leis_portugal.services.anonimizacao import remove_identifiers

    assert remove_identifiers("processos 207008815,207018115 e outros")[0] == "processos ...,... e outros"
    assert remove_identifiers("valor de 1.234,56 euros")[0] == "valor de 1.234,56 euros"
    assert remove_identifiers("€ 291 234 567,89")[0] == "€ 291 234 567,89"


def test_ruido_de_ocr():
    from leis_portugal.services.anonimizacao import ocr_noise

    class Vocab:
        known = {"nomeia", "funcionário", "direcção", "regional", "turismo", "para", "lugar"}

        def has_vector(self, word):
            return word in self.known

    good = "Nomeia o funcionário da Direcção Regional de Turismo para o lugar"
    bad = "Nomeia o fu'ncionário da Direcção Regional de Turis- rno para o luEar"
    assert ocr_noise(Vocab(), good) == 0
    assert ocr_noise(Vocab(), bad) > 0.3
    assert ocr_noise(Vocab(), "") == 0


def test_nomes_em_maiusculas_e_depois_de_rotulos():
    from leis_portugal.services.anonimizacao import anonymize

    assert anonymize("Nome/Firma: BRUNO SA FIGUEIRA NIF/NIPC: 123456789 Cargo: Gerente")[0].startswith(
        "Nome/Firma: B... S... F... NIF/NIPC:"
    )
    assert anonymize("“ALGOPLANT, LDA” e JOÃO MANUEL SILVA FERREIRA, gerente")[0] == "“ALGOPLANT, LDA” e J... M... S... F..., gerente"
    assert anonymize("Sócios: Maria Joana Lopes e Rui Silva")[0] == "Sócios: M... J... L... e R... S..."
    # firmas, sedes e serviços públicos em maiúsculas ficam
    for kept in ("SECRETARIA REGIONAL DAS FINANÇAS", "Sede: EDIFÍCIO MARINA CLUB, AVENIDA ARRIAGA", "Nome/Firma: JOÃO SILVA, LDA"):
        assert anonymize(kept)[0] == kept


def test_nomes_depois_de_tratamentos_listas_e_ocr_mau():
    from leis_portugal.services import anonimizacao as module
    from leis_portugal.services.anonimizacao import anonymize

    module.SURNAMES.update({"Câmara", "Andrade", "Gouveia", "Mendonça"})
    module.EXTRA_FIRST_NAMES.update({"Liliana"})
    try:
        cases = {
            "a cooptação do Sr. Paul McDonald deliberada": "a cooptação do Sr. P... M... deliberada",
            "representada por Vi rgílio de Sousa Encarnação; b)": "representada por V... r... S... E...; b)",
            "Vogais: - Arnalda Mª Vale Fernandes, Directora": "Vogais: - Arnalda Mª V... F..., Directora",
            "Demandada: F... C... L... S.S. Amorim Em processo": "Demandada: F... C... L... S.S. A... Em processo",
            "- MARI AL UDOVIN AGOMES CÂMARA ANDRADE, foi nomeada": "- M... A... U... A... C... A..., foi nomeada",
        }
        for text, expected in cases.items():
            assert anonymize(text)[0] == expected
        # numa tabela, o nome vem colado ao nome da escola: sai a partir do nome próprio
        text = "EB1/PE de São Roque Liliana Afonso Ribeiro 110 (1.º Ciclo)"
        assert anonymize(text, entities=list_entities(text))[0] == "EB1/PE de São Roque L... A... R... 110 (1.º Ciclo)"
        # cargos, firmas e serviços ficam
        for kept in ("O Sr. Vereador disse", "FREITAS & LAURENTINA, LIMITADA", "CÂMARA MUNICIPAL DO FUNCHAL"):
            assert anonymize(kept)[0] == kept
    finally:
        module.SURNAMES.difference_update({"Câmara", "Andrade", "Gouveia", "Mendonça"})
        module.EXTRA_FIRST_NAMES.discard("Liliana")


def test_cargos_e_anexos_do_tribunal_de_contas():
    text = (
        "− Anexo II-D - Jorge Tomás Lemos Barreto, páginas 10 a 20; − Anexo II-E - Rui Tomás Quintela, páginas 21. "
        "Foi elaborada, pela técnica superior Sónia Vilarinho, a Informação. Para: Eng.ª Rita Mourato, data: 2008. "
        "Envia o e-mail da assistente técnica Ana Belmonte, da Secção. Estava presente o Chefe de Divisão José Carlos Tavira. "
        "O demandado Tomás Rui Penedo recorreu. Demandante: Ministério Público Demandado: Rui Tomás Quintela Grave Em processo."
    )
    clean, _ = anonymize(text)
    for word in ("Lemos Barreto", "Quintela", "Vilarinho", "Mourato", "Belmonte", "Tavira", "Penedo", "Grave"):
        assert word not in clean, word


def test_nomes_sem_papel_em_tabelas_e_cargos_longe():
    text = (
        "NOMES VALORES RECEBIDOS 17 Sónia Lemos Vilarinho 01-01-2009 Venc. anterior 683,13 € "
        "TOTAL Jesus Belmonte (h) V... atual 532,08 €. "
        "18.150,00 24-03-2009 Rui Tomás Penedo Quintela Realização de eventos. "
        "«TOMÁS RUI PENEDO BARRETO, Arguido no processo acima referenciado». "
        'nomeadamente o Chefe de Divisão da Divisão de Gestão de Recursos José Tomás Mourato", e outros. '
        "Foi elaborada pela técnica superior Céu Tavira a Informação."
    )
    clean, _ = anonymize(text)
    for word in ("Vilarinho", "Belmonte", "Penedo", "PENEDO", "Mourato", "Tavira"):
        assert word not in clean, word
    assert "Divisão de Gestão de Recursos" in clean
    juiz = "Mais se decide o que consta. Lisboa, 28-11-2012 Tomás Mourato Belmonte (Relator) e mais texto da decisão."
    assert "Tomás Mourato Belmonte" in anonymize(juiz)[0]


def test_localidade_de_residencia_depois_da_morada_tapada():
    # Padrões da verificação às cegas de 24/12/2026 (200 acórdãos da DGSI limpos): a rua saía, a terra ficava.
    casos = [
        ("C…, solteiro, maior, residente na ... …, nº …, …, …. - … …, Valongo, em que foi decretada", "Valongo"),
        ("B………. e esposa C………., residentes na ... ………., …, hab. .., Gondomar, requereram ao abrigo", "Gondomar"),
        ("a testemunha KK, residente na ... ..., ..., .... ...., ..., Paredes, referiu o que ocorreu", "Paredes"),
        ("O recorrente B………, residente na ..., n.º …., no Marco de Canaveses, na qualidade de chamado", "Canaveses"),
        ("AA, residente na rua ..., ..., Rio Tinto, Gondomar, intentou procedimento contra BB", "Rio Tinto"),
        ("contra C…, residente na ... …, … – . C Tras/ ….-… Amarante, e D…, residente", "Amarante"),
        ("I………., residente em ... de ………., Concelho de Felgueiras, transferiu a responsabilidade", "Felgueiras"),
        ("filha de EE e de FF, residente na ... ..... , ..., Lavadores, Vila Nova de Gaia; imputando a ambos", "Lavadores"),
        ("BB, titular do N.I.F. ..., residente em ... ..., ..., ... Penafiel. - Procedemos agora", "Penafiel"),
        ("aquela era pertença sua e da sua irmã N…, actualmente a viver em Espinho, s) Com espanto", "Espinho"),
        ("vindo então para Portugal, fixando ambos residência em ..., Matosinhos, aí explorando um restaurante", "Matosinhos"),
        ("DD veio do Brasil, passando a residir com o arguido e com a mãe, em ..., Valongo. Em data", "Valongo"),
        ("seguindo para o interior da sua residência, sita também no lugar de Fonte Arcada; 8. A sachola", "Fonte Arcada"),
        ("vive com uma sua tia e irmão, no lugar de Sanfins, não frequentou a escola", "Sanfins"),
        ("o agregado familiar reside na ... ..., ..., ... ..., Lousada, correspondente a uma habitação", "Lousada"),
        ("Reside na habitação dos progenitores da companheira, situada na Travessa ..., ..., ... Trofa. O agregado", "Trofa"),
        ("a aquisição do prédio urbano, sito em Cabanas, Tavira, composto de casa de habitação", "Cabanas"),
        ("solteiro, nascido a 3 Mar 85 em Vila Chã, mariscador, filho de BB", "Vila Chã"),
        ("a autora (A.) reside com os seus pais no ........ do prédio sito na Rua ............., nº ...., no Bonfim – resposta", "Bonfim"),
    ]
    for text, place in casos:
        clean, found = remove_identifiers(text)
        assert place not in clean, (place, clean)
    # O resto da frase fica.
    clean, _ = remove_identifiers(casos[0][0])
    assert clean.endswith(", em que foi decretada")
    # Um país não identifica ninguém, nem a lei que se segue.
    for text in ("Era residente em França.\nFoi ouvido.", "uma testemunha que reside atualmente na Suíça – H… - que"):
        assert remove_identifiers(text)[0] == text


def test_datas_de_nascimento_em_todos_os_formatos():
    casos = [
        ("1. Autora nasceu em 12-03-1961 2. No dia", "12-03-1961"),
        ("o Recorrente nasceu no dia 04-11-1990, tendo 27 anos à data", "04-11-1990"),
        ("tendo o BB então 17 anos de idade, pois nasceu em 3 de Maio de 2001, sendo que", "Maio de 2001"),
        ("Os apresentantes nasceram respectivamente em 1965.04.12 e 1968.09.30 e são casados", "1968.09.30"),
        ("O menor nasceu no dia 21-07-2009 (art. 3.º); 4.", "21-07-2009"),
        ("A) O menor D… nasceu em 14/02/2012, nesta data os progenitores", "14/02/2012"),
        ("- D… nasceu a 2 de Junho de 2015 e foi registado como filho", "Junho de 2015"),
        ("pelos dois filhos menores do casal, nascidos em ... e 9 de Outubro de 2010, e pelo pai", "Outubro de 2010"),
        ("A Requerente B......... nasceu em 22-05- 1999 e é filha do Requerido.", "1999"),
        ("O autor AA nasceu em .../.../1957 e a Autora CC nasceu em .../.../1960.", "1957"),
        ("AA, solteiro, nascido a 3 Mar 85 em Vila Chã, mariscador", "Mar 85"),
    ]
    for text, value in casos:
        clean, _ = remove_identifiers(text)
        assert value not in clean, (value, clean)
    assert "Decreto-Lei n.º 12/2001, de 3 de Maio de 2001" in remove_identifiers("Decreto-Lei n.º 12/2001, de 3 de Maio de 2001")[0]


def test_numeros_que_identificam_bens_de_particulares():
    casos = [
        ("transferido, por via da apólice 0045.10.123.456, para a demandada", "0045.10.123.456"),
        ("titulado pela apólice nº 45 1234567, do ramo multirriscos", "1234567"),
        ("por crédito na conta de Depósitos à Ordem n.º 123, actualmente 45678901234, o montante", "45678901234"),
        ("eram titulares da conta de depósitos à ordem n.º D/O 123/45/678901-2, sediada no balcão", "678901-2"),
        ("eram titulares da conta D/O 123/45/67890-1, sediada no balcão", "67890-1"),
        ("prédio esse que está descrito na CPR de Viseu, sob o nº 01234/190598, estando", "01234/190598"),
        ("um motociclo de marca Yamaha, cor preta, com matrícula Espanha AB12345, quadro n.º 4XY-123456, em bom estado", "AB12345"),
        ("um motociclo, quadro n.º 4XY-123456, em bom estado", "4XY-123456"),
        ("O Réu entregou à Autora o cheque n.º 12345678901, da Caixa", "12345678901"),
        ("[disponível em https://www.fpf.pt/Jogadores/Ficha-de-Jogador/playerId/1234567], ou seja", "1234567"),
        ("com o aparcamento n.º 3, inscrita na respetiva matriz sob o art.º 1234.º (…)", "1234"),
        ("o prédio rústico inscrito na matriz sob o art. 567º, com a restituição", "567"),
        ("o veículo com a matrícula ..-..-ZX, marca BMW", "ZX"),
        ("um GPS, marca ..., com o n.º de série 4AB123456, de cor preta", "4AB123456"),
    ]
    for text, value in casos:
        clean, _ = remove_identifiers(text)
        assert value not in clean, (value, clean)
    lei = "nos termos do artigo 1305.º do Código Civil e do art. 21.º, n.º 1, da Lei n.º 23/2007"
    assert remove_identifiers(lei)[0] == lei


def test_segunda_amostra_as_cegas_da_dgsi():
    # Padrões da 2.ª verificação às cegas (24/12/2026, n=198), com nomes, terras e números inventados.
    cortar = [
        ("prédio descrito na 1.ª Conservatória do Registo Predial de Vila N. de Gaia sob o n.º 01234 e", "01234"),
        ("descrito sob o nº. 5678, a fls. 12, do Livro B-34, e", "5678"),
        ("Na ficha n.º 4321, da Conservatória", "4321"),
        ("descrito no Registo Predial sob o nº 765/19990101", "765/19990101"),
        ("inscrito na matriz predial rústica da freguesia de S. Tiago sob o art. 345 da Secção M", "345"),
        ("inscrito na respectiva matriz sob os artigos 12, 13 e 14.", "13"),
        ("correspondente ao anterior artigo 987 da secção D", "987"),
        ("descrita na Repartição de Finanças, sob o artigo 4455", "4455"),
        ("às contas 123456789 e 987654321", "987654321"),
        ("o empréstimo n.º 0012345678", "0012345678"),
        ("contrato de crédito à habitação com o n.º 7766554433", "7766554433"),
        ("certificado de aforro - série B, nº 112233445", "112233445"),
        ("com o PIN 4321", "4321"),
        ("o aderente 5544332", "5544332"),
        ("processo clínico n.º 998877", "998877"),
        ("o telemóvel com o 1MEI 356789012345678", "356789012345678"),
        ("apólice n. 20123456", "20123456"),
        ("residentes na ...º, Esq., Norte, ….., Valbom.", "Valbom"),
        ("residente no ... e freguesia de ………., Gondomar.", "Gondomar"),
        ("moradora no ..., junto da …… – Lordelo.", "Lordelo"),
        ("passou a residir na cidade de Fafe.", "Fafe"),
        ("fixou residência em Amarante.", "Amarante"),
        ("prestou termo de identidade e residência (em Paredes).", "Paredes"),
        ("nascera em 3 de Maio de 1990.", "1990"),
        ("nasceram, respetivamente, a 12.03.2005 e 13.04.2007.", "2007"),
        ("A 3 de Maio de 2001, nasceu FF.", "2001"),
        ("Em 12.03.2005, os requerentes tiveram a sua primeira filha.", "2005"),
        ("atingiu a maioridade no dia 12/03/2010.", "2010"),
        ("AA Quintela foi submetido a exame.", "Quintela"),
        ("o referido menor FF Quintela disse", "Quintela"),
    ]
    for text, value in cortar:
        clean, _ = anonymize(text)
        assert value not in clean, (value, clean)
    ficar = [
        "com a diligência a ter lugar em 12.03.2010.",
        "a audiência teve lugar em 12/03/2010.",
        "situado em frente à porta",
        "residentes em ..., Estado de Connecticut / EUA.",
        "proferido no processo n. 123/09.3TBPRT",
        "artigo 50.º e ss. do CP",
        "conforme o artigo 1234.º do Código Civil",
        "CJ-91-IV-231",
        "dgsi.pt/jtre.nsf/x/dbf553618c1eb912345678b1002ee558?OpenDocument",
        "com o valor patrimonial de 12.345,95 €",
        "na Estrada Nacional nº 106",
        "código de 4 dígitos",
    ]
    for text in ficar:
        assert remove_identifiers(text)[0] == text, text


def test_amostra_conta_os_processos_da_recolha_inteira(tmp_path):
    # As opções para limpar uma amostra com a contagem da recolha inteira correm sem erro e não cortam o juiz.
    inteira, amostra, saida = tmp_path / "inteira", tmp_path / "amostra", tmp_path / "saida"
    for pasta in (inteira, amostra, inteira / ".entidades"):
        pasta.mkdir()
    texto = "Relatório do juiz Albano Quaresma."
    registos = [{"id": f"r{n}", "processo": f"p{n}", "texto": texto} for n in range(5)]
    (inteira / "jstj.jsonl").write_text("".join(json.dumps(r) + "\n" for r in registos), encoding="utf-8")
    entidades = [{"id": r["id"], "entidades": {"texto": [[18, 33, "Albano Quaresma"]]}} for r in registos]
    (inteira / ".entidades" / "jstj.jsonl").write_text("".join(json.dumps(e) + "\n" for e in entidades), encoding="utf-8")
    (amostra / "jstj.jsonl").write_text(json.dumps(registos[0]) + "\n", encoding="utf-8")
    argumentos = ["anonimizar", "--entrada", str(amostra), "--saida", str(saida), "--sem-ner", "--minimo-processos", "3"]
    assert main([*argumentos, "--contar-em", str(inteira), "--entidades-de", str(inteira / ".entidades")]) == 0
    assert "Albano Quaresma" in (saida / "jstj.jsonl").read_text(encoding="utf-8")


def test_terceira_amostra_as_cegas_da_dgsi():
    # Padrões da 3.ª verificação às cegas (24/12/2026, n=198), com nomes, terras e números inventados.
    from leis_portugal.services.anonimizacao import load_surnames

    load_surnames(Path(__file__).resolve().parents[1] / "config" / "apelidos.txt")
    cortar = [
        ("prédio descrito na 1a Conservatória do Registo Predial de Braga sob o n.°01234 do Livro 56", "01234"),
        ("descrito sob o n.º 345/19980101 – B, e", "345/19980101"),
        ("descrito sob o n° 4455/Gualtar, e", "Gualtar"),
        ("inscrito sob o art. 678-A e", "678"),
        ("sob os art.os 345 urbano e 346 rústico", "346"),
        ("o actual artigo 2345.º urbano da união das freguesias", "2345"),
        ("conta titulada pela Autora, n.o 0123456789", "0123456789"),
        ("utilizador do telemóvel n.º 912 345 678", "345"),
        ("utilizador dos números de telemóvel 912345678 e 934567890", "934567890"),
        ("com o n. o de arma 12345B", "12345B"),
        ("o ciclomotor 1-ABC-12-34", "1-ABC-12-34"),
        ("residiram em Ponte da Barca.", "Barca"),
        ("natural da freguesia ..., concelho da Maia.", "Maia"),
        ("nascido a ..., na Freguesia de Vilar, Barcelos.", "Barcelos"),
        ("O menor FF nasceu na Suíça em 3 de Maio de 2010.", "2010"),
        ("conhecido pelas alcunhas de «Zé Pequeno», «Pardal»", "Pardal"),
        ("AA, residente em Valbom. Mais tarde, em Valbom, encontrou", "Valbom"),
        ("a arguida AA Quintela encontrou o Quintela.", "Quintela"),
        ("veículo matrícula 12-AB-34; o 12-AB-34 seguia", "12-AB-34"),
    ]
    for text, value in cortar:
        clean, _ = anonymize(text)
        assert value not in clean, (value, clean)
    ficar = [
        "os moradores de Fonte Velha, compartes do baldio",
        "“GG Portugal, S.A.”",
        "II Volume, p. 3",
        "DD Ferreira Sociedade de Advogados",
        "intentou, no Tribunal do Trabalho de Braga, a acção",
        "lavrado no Cartório Notarial de Braga",
        "Doc. n.º 10/ IX-36-10",
        "por email para geral@seg-social.pt",
        "subscritos em Junho de 2005",
        "AA, residente em Valbom. Tribunal Judicial da Comarca de Valbom",
    ]
    for text in ficar:
        clean, _ = anonymize(text)
        assert text.split(".")[-1].strip() in clean if text.startswith("AA, residente") else clean == text, (text, clean)


def test_quarta_amostra_as_cegas_da_dgsi():
    # Padrões da amostra c (24/12/2026, n=196), com nomes, terras e números inventados.
    from leis_portugal.services.anonimizacao import load_surnames

    load_surnames(Path(__file__).resolve().parents[1] / "config" / "apelidos.txt")
    cortar = [
        ("cheques da arguida AA com os n°s. 1234567, 2345678 e 3456789", "3456789"),
        ("o cheque n. 7654321 de fls. 4", "7654321"),
        ("com os NIFS 123456789 e ...", "123456789"),
        ("descrito na Conservatória do Registo Predial de Braga sob o art.º 1234/19990101, e", "1234"),
        ("actualmente artigo 4567º urbano", "4567"),
        ("artigo matricial rústico (8899)", "8899"),
        ("inscrito na matriz predial sob os arts. 123 e 124", "124"),
        ("com residência habitual na Rua ..., …, Amarante.", "Amarante"),
        ("residente na ..., município do Marco.", "Marco"),
        ("optado por viver na zona da Trofa", "Trofa"),
        ("deste casamento nasceram três filhos: D, em 12/03/90, B, em 14/05/92, e C, em 01/02/95.", "12/03/90"),
        ("consta do contrato a sua data de nascimento:3/4/1980]", "1980"),
    ]
    for text, value in cortar:
        clean, _ = anonymize(text)
        assert value not in clean, (value, clean)
    ficar = [
        "acórdão do Juízo Central Criminal de Braga",
        "em meados de Outubro de 2004",
        "exigidas nos PEF nºs 3476200801234567",
        "no total de 1.500,00€ em numerário",
        "exame pericial n.º 123456789-BTX",
        "do actual artigo 123.º, n.º 1 e 2",
        "medida no Centro Educativo Santo António",
    ]
    for text in ficar:
        assert anonymize(text)[0] == text, text
    repetido = anonymize("AA, residente em Valbom, foi julgado no Juízo Central Criminal de Valbom. Em Outubro, AA saiu de Valbom.")[0]
    assert "Juízo Central Criminal de Valbom" in repetido and "saiu de Valbom" not in repetido and "Outubro" in repetido
