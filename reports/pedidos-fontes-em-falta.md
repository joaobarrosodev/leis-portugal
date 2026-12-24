# Pedidos de autorização às fontes em falta: rascunhos (23/12/2026)

**Nenhum destes pedidos foi enviado.** São rascunhos para o João rever. O levantamento que os justifica está em [`fontes-em-falta.md`](fontes-em-falta.md), e o modelo é o do pedido à ANACOM ([`pedido-anacom.md`](pedido-anacom.md)).

Só há rascunho para as quatro entidades em que o site limita a reutilização ou recusa clientes automáticos. Para as fontes «por ver», primeiro lê-se o site.

## Para onde enviar

| Entidade | Endereço | De onde vem |
|---|---|---|
| Autoridade da Concorrência | adc@concorrencia.pt | página «Termos & Condições» do site, lida a 23/12/2026 (escrito «adc(at)concorrencia.pt») |
| ANAC | por confirmar | o site respondeu 403; ver a página de contactos num browser |
| IMT | por confirmar | o site tem verificação anti-robôs; ver a página de contactos num browser |
| DGS | por confirmar | não se leu a página de contactos |

## Texto comum

> **Assunto:** Pedido de autorização para reutilizar os documentos publicados no site da [ENTIDADE] num acervo aberto de direito português
>
> Exmos. Senhores,
>
> Escrevo em nome do projeto leis-portugal (<https://github.com/joaobarrosodev/leis-portugal>), um repositório público e gratuito que reúne o direito português em formato aberto. Já reúne a legislação do Diário da República, o direito da União Europeia, os acórdãos do Tribunal Constitucional e as decisões da CNPD. Cada texto fica ligado à sua fonte oficial e com a atribuição da entidade que o publica. Sobre o acervo funciona uma aplicação gratuita que corre no computador de cada pessoa e encontra e explica o que a lei diz, citando os artigos. Não presta consulta jurídica.
>
> Gostaríamos de juntar ao acervo [O QUE SE PEDE]. Os regulamentos publicados no Diário da República já estão no acervo por essa via e não seriam recolhidos de novo.
>
> Antes de recolher o que quer que seja, pedimos a V. Exas. autorização, porque [MOTIVO].
>
> A reutilização que propomos é esta:
>
> 1. **O que se recolhe:** a página de cada documento (título, data, tipo e texto) e o PDF anexo, de que se extrai o texto.
> 2. **Como e com que frequência:** uma recolha inicial, a um pedido por segundo no máximo (ou no ritmo que indicarem), identificada com um User-Agent próprio do projeto. Depois, uma verificação periódica só dos documentos novos. Se preferirem outra via (uma exportação em bloco, um feed ou um endereço próprio), adaptamo-nos.
> 3. **Integridade e atribuição:** o texto fica tal como publicado. Cada registo indica a [ENTIDADE] como fonte, tem a ligação para o documento original e diz que só o documento oficial faz fé.
> 4. **Licença e uso:** o código do projeto é aberto (licença MIT). Os textos recolhidos não ficam sob essa licença: mantêm as condições de cada fonte, e para a [ENTIDADE] seriam as que V. Exas. fixarem. Para que os documentos possam ser pesquisados, o texto é dividido em partes e indexado.
> 5. **Dados pessoais:** nenhum nome, contacto ou identificador de pessoas singulares é publicado. Os documentos passam por uma limpeza antes de entrarem no acervo, e retiramos o que nos for indicado.
>
> Em concreto, pedimos que nos digam:
> - se autorizam esta reutilização e com que condições de atribuição;
> - se autorizam a recolha automática no ritmo indicado (ou noutro), ou se existe uma exportação ou API que prefiram que usemos;
> - se autorizam a divisão e indexação dos textos para pesquisa e a sua redistribuição no repositório público.
>
> Retiraremos qualquer conteúdo a pedido da [ENTIDADE]. Estamos disponíveis para qualquer esclarecimento.
>
> Com os melhores cumprimentos,
>
> João Barroso
> Projeto leis-portugal — <https://github.com/joaobarrosodev/leis-portugal>

## O que muda em cada pedido

| Entidade | [O QUE SE PEDE] | [MOTIVO] |
|---|---|---|
| Autoridade da Concorrência | as decisões, recomendações e pareceres que a AdC publica em www.concorrencia.pt e na pesquisa de decisões (extranet.concorrencia.pt) | os termos e condições do site dizem que o conteúdo e a estrutura estão protegidos por direitos de autor e que todos os direitos estão reservados, e não preveem a reutilização |
| ANAC | os regulamentos, as circulares de informação aeronáutica e as decisões que a ANAC publica em www.anac.pt e que não saem no Diário da República | o site recusa o acesso de clientes automáticos, e não quisemos insistir sem autorização |
| IMT | as deliberações e instruções técnicas que o IMT publica em www.imt-ip.pt e que não saem no Diário da República | o site tem uma verificação que trava o acesso automático, e não a contornamos |
| DGS | as normas e orientações que a DGS publica em www.dgs.pt | o `robots.txt` do site fecha as pastas `/upload/` e `/processos/` a agentes automáticos e pede 120 segundos entre pedidos |

## Notas para o João

- **ANAC e IMT:** a lista do que publicam («circulares de informação aeronáutica», «instruções técnicas») é do que se sabe destas entidades. Não se conseguiu ler nenhum dos dois sites. Convém confirmar num browser antes de enviar.
- **DGS:** não se verificou se os PDF das normas estão mesmo nas pastas fechadas. Se não estiverem, o pedido deixa de ser preciso.
- **O ponto 5** aplica a regra de 19/12 (nada de nomes de pessoas singulares em nada que se publique). É diferente do pedido à ANACOM, que dizia que os documentos ficavam como publicados.
- **Fins comerciais:** o texto não diz «sem fins comerciais». Se quiseres prometê-lo, acrescenta-se na última pergunta, como no pedido à ANACOM.
- Quando houver resposta, regista-se no `PENDENTE.md` («À espera de terceiros»).
