# Material Suplementar — Validação Formal em OWL 2 DL (ISKO Brasil 2027)

Este repositório disponibiliza os artefatos suplementares de verificação formal em **OWL 2 DL** referentes ao artigo *"Da autoridade do texto à autoridade do modelo: organização do conhecimento, mediação e re-mistificação na era da inteligência artificial generativa"* (Congresso **ISKO Brasil 2027**).

*(Nota: texto redigido sem identificação explícita de autoria para compatibilidade com avaliação duplo-cega.)*

---

## 1. Resumo do experimento (Seção 5 do artigo)

Os dois cenários modelam o caso de homonímia entre o papa Leão XIV (`leaoXIV`) e o filósofo Robert W. Prevost (`robertWPrevost`) diante da obra de autoria única `probabilityTheisticExplanation` (`LivroDeAutoriaUnica ⊑ ≤1 temAutor.⊤`, sendo `temAutor ≡ autorDe⁻`):

- **Cenário A (`out/cenario_A.ttl` / `out/cenario_A.owl`) — Com o axioma (5) (`leaoXIV owl:differentFrom robertWPrevost`):**
  - Ao acrescentar a asserção (6) (`leaoXIV autorDe probabilityTheisticExplanation`), a ontologia torna-se **inconsistente** (`owl:Thing SubClassOf owl:Nothing`).
  - O módulo de explicação do ROBOT (`robot explain --mode inconsistency`) com HermiT retorna **uma única justificativa**, formada exatamente pelos **6 axiomas (1) a (6)** ([`out/explicacao_A.md`](./out/explicacao_A.md)).

- **Cenário B (`out/cenario_B.ttl` / `out/cenario_B.owl`) — Sem o axioma (5):**
  - A ontologia permanece **consistente**. Como a OWL não adota a *Unique Name Assumption* (UNA), o raciocinador conclui que `leaoXIV` e `robertWPrevost` designam o mesmo indivíduo (`owl:sameAs`).
  - Essa fusão de identidades **não** é exibida por padrão nas inferências do `robot reason` nem em `leaoXIV.equivalent_to` no Owlready2 (`[]`); torna-se visível diante de uma consulta explícita aos membros da classe nominal `{robertWPrevost}` (`OneOf([rob])` no Owlready2 e `robot explain --mode entailment --axiom "leaoXIV Type: {robertWPrevost}"`, [`out/explicacao_B_type.md`](./out/explicacao_B_type.md)).

![Figura 2 — Saídas do raciocinador nos dois cenários](./out/fig2.png)

---

## 2. Estrutura do repositório

| Arquivo | Descrição |
| :--- | :--- |
| [`teste_homonimo.py`](./teste_homonimo.py) | Script Python (`owlready2` + HermiT) para reproduzir os Cenários A e B e a consulta nominal `{robertWPrevost}`. |
| [`out/cenario_A.ttl`](./out/cenario_A.ttl) / [`.owl`](./out/cenario_A.owl) | Ontologia do Cenário A (com o axioma de distinção `owl:differentFrom`). |
| [`out/cenario_B.ttl`](./out/cenario_B.ttl) / [`.owl`](./out/cenario_B.owl) | Ontologia do Cenário B (sem `owl:differentFrom`). |
| [`out/explicacao_A.md`](./out/explicacao_A.md) | Justificativa mínima única (6 axiomas) da inconsistência do Cenário A gerada pelo HermiT via ROBOT. |
| [`out/explicacao_B_type.md`](./out/explicacao_B_type.md) | Justificativa mínima única (5 axiomas) do entailment `leaoXIV Type {robertWPrevost}` no Cenário B. |
| [`out/explicacao_B_nominal.md`](./out/explicacao_B_nominal.md) | Justificativa equivalente em forma de subsunção de nominais (`{leaoXIV} SubClassOf {robertWPrevost}`). |
| [`out/cenario_B_inferido.owl`](./out/cenario_B_inferido.owl) | Saída padrão de `robot reason --reasoner hermit` sobre o Cenário B. |
| [`out/cenario_B_inferido_ampliado.owl`](./out/cenario_B_inferido_ampliado.owl) | Saída de `robot reason` com geradores ampliados de axiomas sobre o Cenário B. |
| [`out/resultados_owlready2.txt`](./out/resultados_owlready2.txt) | Log bruto completo da execução do script `teste_homonimo.py`. |
| [`out/fig2.png`](./out/fig2.png) e [`out/gerar_fig2.py`](./out/gerar_fig2.py) | Figura 2 (300 dpi) gerada a partir das saídas reais e seu script gerador. |
| [`out/versoes.txt`](./out/versoes.txt) | Registro exato das versões de Java, ROBOT, HermiT, Python e Owlready2. |
| [`out/relatorio_figura2.md`](./out/relatorio_figura2.md) | Relatório de confronto entre as afirmações da Seção 5 do artigo e as saídas reais do raciocinador. |
| [`out/relatorio_referencias.md`](./out/relatorio_referencias.md) | Verificação bibliográfica em fontes primárias (ABNT NBR 6023). |
| [`out/llull_hd.jpg`](./out/llull_hd.jpg) | Digitalização em alta resolução da folha de rosto da *Arbor scientiae* (Domínio Público, Getty Research Institute / Internet Archive `gri_33125008480259`). |

---

## 3. Ambiente de verificação registrado

- **Java:** OpenJDK `25.0.5 LTS` (Eclipse Temurin)
- **ROBOT:** `1.9.11` (OWL API `4.5.29` / HermiT `1.4.5.456`)
- **Python / Owlready2:** Python `3.13.17` / `owlready2 0.51` (HermiT `1.3.8.1099`)

---

## 4. Como reproduzir

### 4.1. Via ROBOT + HermiT

```bash
# Baixar o ROBOT
curl -L -o robot.jar https://github.com/ontodev/robot/releases/latest/download/robot.jar

# Converter .ttl para RDF/XML (.owl)
java -jar robot.jar convert --input out/cenario_A.ttl --output out/cenario_A.owl
java -jar robot.jar convert --input out/cenario_B.ttl --output out/cenario_B.owl

# Cenário A: verificar inconsistência (espera falha) e gerar justificativa
java -jar robot.jar reason  --reasoner hermit --input out/cenario_A.ttl
java -jar robot.jar explain --reasoner hermit --input out/cenario_A.ttl \
  --mode inconsistency --max 10 --explanation out/explicacao_A.md

# Cenário B: verificar consistência e explicar entailment de identidade
java -jar robot.jar reason  --reasoner hermit --input out/cenario_B.ttl --output out/cenario_B_inferido.owl
java -jar robot.jar explain --reasoner hermit --input out/cenario_B.ttl \
  --mode entailment --max 10 --axiom "leaoXIV Type: {robertWPrevost}" --explanation out/explicacao_B_type.md
```

### 4.2. Via Python (`owlready2` + HermiT) e regeneração da Figura 2

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows:     .\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
python teste_homonimo.py > out/resultados_owlready2.txt 2>&1
python out/gerar_fig2.py
```
