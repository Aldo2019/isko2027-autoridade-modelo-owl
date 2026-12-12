# Relatório de Verificação Formal e Substituição da Figura 2

**Documento-base:** `ISKO_Brasil_2027_Da_autoridade_do_texto_a_autoridade_do_modelo_v4.docx`  
**Documento gerado:** `ISKO_Brasil_2027_Da_autoridade_do_texto_a_autoridade_do_modelo_v5.docx` e `..._v5.pdf`  
**Data da verificação:** 07/12/2026  

---

## 1. Versões das ferramentas registradas (`out/versoes.txt`)

- **Java:** OpenJDK 25.0.5 LTS (`Temurin-25.0.5+8`, 64-Bit Server VM)
- **ROBOT:** `ROBOT version 1.9.11` (OWL API `4.5.29`; HermiT embutido: `net.sourceforge.owlapi:org.semanticweb.hermit 1.4.5.456`)
- **Python / Owlready2:** Python `3.13.17` | `owlready2 0.51` (HermiT embutido: `1.3.8.1099`)
- **Protégé instalado localmente:** `Protégé 5.6.7` (`<LOCAL>/Protege-5.6.7`, plugins `org.semanticweb.hermit-1.4.3.456.jar`, `explanation-workbench-3.0.1.jar`, `org.coode.dlquery-4.0.1.jar`) — *não utilizado via GUI; a reprodução e geração da Figura 2 foram realizadas por linha de comando com ROBOT 1.9.11 e Owlready2 0.51.*
- **LibreOffice:** `LibreOffice 26.8.3.1`

---

## 2. Ontologias utilizadas e comandos executados

Foram utilizados os arquivos `.ttl` do repositório do autor (`cenario_A_com_distincao.ttl` e `cenario_B_sem_distincao.ttl`, copiados sem alteração de axiomas para `out/cenario_A.ttl` e `out/cenario_B.ttl`).

> **Observação de nomenclatura (sem impacto lógico):** Nos arquivos `.ttl` do repositório, o prefixo base é `http://example.org/homonimo#` e a classe chama-se `:LivroDeAutoriaUnica` (sem acento e sem `rdfs:label "LivroDeAutoriaÚnica"@pt`), enquanto o texto da Seção 5 do `.docx` grafa `LivroDeAutoriaÚnica` (com acento). Os axiomas lógicos (1) a (6) são idênticos.

### Comandos executados

```powershell
# 1. Cenário A — verificação de consistência (falha esperada com código de saída 1)
java -jar robot.jar reason --reasoner hermit --input out\cenario_A.ttl --output out\cenario_A_reasoned.owl

# 2. Cenário A — explicação da inconsistência (solicitando até 10 justificativas)
java -jar robot.jar explain --reasoner hermit --input out\cenario_A.ttl --mode inconsistency --max 10 --explanation out\explicacao_A.md

# 3. Cenário B — verificação de consistência (código de saída 0)
java -jar robot.jar reason --reasoner hermit --input out\cenario_B.ttl --output out\cenario_B_inferido.owl

# 4. Cenário B — teste com geradores ampliados de axiomas
java -jar robot.jar reason --reasoner hermit --input out\cenario_B.ttl --axiom-generators "SubClass EquivalentClass DisjointClasses ClassAssertion PropertyAssertion InverseObjectProperties ObjectPropertyCharacteristic SubObjectProperty" --output out\cenario_B_inferido_ampliado.owl

# 5. Cenário B — explicação em modo entailment no ROBOT 1.9.11
# (Nota: `leaoXIV SameAs: robertWPrevost` não é aceito pelo parser Manchester do ROBOT, que espera `Type:` para asserções de indivíduo;
#  `leaoXIV Type: {robertWPrevost}` e `{leaoXIV} SubClassOf {robertWPrevost}` são aceitos e retornam a justificativa completa.)
java -jar robot.jar explain --reasoner hermit --input out\cenario_B.ttl --mode entailment --max 10 --axiom "leaoXIV Type: {robertWPrevost}" --explanation out\explicacao_B_type.md
java -jar robot.jar explain --reasoner hermit --input out\cenario_B.ttl --mode entailment --max 10 --axiom "{leaoXIV} SubClassOf {robertWPrevost}" --explanation out\explicacao_B_nominal.md

# 6. Execução do script Python (Owlready2 0.51 + HermiT 1.3.8.1099)
.\.venv\Scripts\python.exe teste_homonimo.py > out\resultados_owlready2.txt 2>&1

# 7. Geração da Figura 2 (300 dpi) a partir das saídas reais e atualização do .docx / PDF
.\.venv\Scripts\python.exe out\gerar_fig2.py
.\.venv\Scripts\python.exe out\atualizar_docx.py
```

---

## 3. Confronto entre as afirmações da Seção 5 e as saídas reais

| # | Afirmação na Seção 5 do artigo | Status | Evidência obtida |
|---|--------------------------------|--------|------------------|
| 1 | *"Acrescentada a asserção (6), a ontologia torna-se inconsistente."* | **CONFIRMADA** | `robot reason --reasoner hermit --input out/cenario_A.ttl` encerrou com código de saída `1` e mensagem: `ERROR org.obolibrary.robot.ReasonerHelper - The ontology is inconsistent.` (`out/robot_reason_A.log`). No `owlready2 0.51`, `sync_reasoner_hermit(w)` lançou `OwlReadyInconsistentOntologyError` (`out/resultados_owlready2.txt`). |
| 2 | *"O módulo de explicação retornou uma única justificativa, formada exatamente pelos axiomas (1) a (6)."* | **CONFIRMADA** | `robot explain --reasoner hermit --input out/cenario_A.ttl --mode inconsistency --max 10 --explanation out/explicacao_A.md` retornou **exatamente 1 justificativa** para `Thing SubClassOf Nothing`, composta pelos **6 axiomas**: `autorDe InverseOf temAutor` (1), `LivroDeAutoriaUnica SubClassOf temAutor max 1 Thing` (2), `probabilityTheisticExplanation Type LivroDeAutoriaUnica` (3), `robertWPrevost autorDe probabilityTheisticExplanation` (4), `leaoXIV DifferentFrom robertWPrevost` (5) e `leaoXIV autorDe probabilityTheisticExplanation` (6). |
| 3 | *"Sem o axioma (5), o raciocinador não acusa erro: conclui que leaoXIV e robertWPrevost designam o mesmo indivíduo."* | **CONFIRMADA** | `robot reason --reasoner hermit --input out/cenario_B.ttl` encerrou com código `0` (ontologia consistente). No `owlready2 0.51`, `sync_reasoner_hermit(w)` concluiu sem erro (`Resultado: CONSISTENTE`). A implicação de identidade (`leaoXIV = robertWPrevost`) foi confirmada tanto pela reclassificação de `leaoXIV` na classe nominal `MesmoQueRobert ≡ OneOf([rob])` (`True`) no `owlready2` quanto pela justificativa única de 5 axiomas — (1), (2), (3), (4) e (6) — retornada por `robot explain --mode entailment --axiom "leaoXIV Type: {robertWPrevost}"` (`out/explicacao_B_type.md`) e `--axiom "{leaoXIV} SubClassOf {robertWPrevost}"` (`out/explicacao_B_nominal.md`). |
| 4 | *"Essa conclusão não aparece entre as inferências exibidas por padrão; só se torna visível diante de uma consulta explícita sobre os membros da classe {robertWPrevost}."* | **CONFIRMADA (com ressalva técnica sobre Protégé)** | Em `robot reason` (tanto com parâmetros padrão em `out/cenario_B_inferido.owl` quanto com geradores ampliados em `out/cenario_B_inferido_ampliado.owl`) e em `owlready2` (`sync_reasoner_hermit(w, infer_property_values=True)` → `list(leao.equivalent_to) == []`, `False`), a identidade `owl:sameAs` **não** é materializada nem exibida por padrão; ela só se torna visível mediante consulta explícita pela classe nominal `{robertWPrevost}` (`MesmoQueRobert ≡ OneOf([rob])` no `owlready2` ou `robot explain --axiom "leaoXIV Type: {robertWPrevost}"`). *Ressalva:* o comportamento da aba *Individuals by class / Same Individual As* na interface gráfica do Protégé 5.6.7 não foi testado nesta execução automatizada (apenas ROBOT 1.9.11 e Owlready2 0.51, que são exatamente as ferramentas citadas na Seção 5 do artigo). |
| 5 | *Versões citadas: ROBOT 1.9.11 e Owlready2 0.51.* | **CONFIRMADA** | Confirmadas em `out/versoes.txt`: `ROBOT version 1.9.11` (HermiT `1.4.5.456`) e `owlready2 0.51` (HermiT `1.3.8.1099`), sobre Python `3.13.17` e OpenJDK `25.0.5 LTS`. |

---

## 4. Registro da substituição da Figura 2 no `.docx` e conferência do PDF

- **Arquivo de mídia no `.docx` original (`v4`):** No pacote `ISKO_Brasil_2027_Da_autoridade_do_texto_a_autoridade_do_modelo_v4.docx`, a imagem da Figura 2 encontrava-se em `word/media/image3.png` (relacionamento `rId7`, `<wp:docPr id="3" name="image3.png"/>`, dimensões originais `cx="4500000" cy="3511245"` = 12,50 cm × 9,75 cm). O arquivo foi substituído preservando o mesmo nome interno (`word/media/image3.png`) para manter todas as referências intactas.
- **Nova imagem (`fig2.png`):** Vetorial renderizada a 300 dpi em fundo branco (15,5 cm × 12,0 cm), inserida com largura de **14,5 cm** (`cx="5220000" cy="4041290"` EMU, altura proporcional 11,23 cm).
- **Linha `Fonte:` alterada:**  
  - *Antes:* `Fonte: Elaborado pelo autor (2027), com base nas saídas do HermiT e do ROBOT.`  
  - *Depois:* `Fonte: Elaborado pelo autor (2027), a partir das saídas do HermiT 1.4.5.456 no ROBOT 1.9.11 e do HermiT 1.3.8.1099 no Owlready2 0.51.`
- **Nenhum outro texto do `.docx` foi alterado.**
- **Conferência visual do PDF (`..._v5.pdf`, gerado via LibreOffice 26.8.3.1):**
  - **Quebra de página da Figura 2:** Não ocorre; a Figura 2 aparece integralmente na **página 9**.
  - **Posição de legenda e fonte:** Legenda (`Figura 2. Saídas do raciocinador nos dois cenários`) imediatamente acima da figura; linha `Fonte:` imediatamente abaixo.
  - **Total de páginas:** **13 páginas** (dentro do limite máximo de 15 páginas).
