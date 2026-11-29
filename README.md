# Assinatura Digital com RSA-PSS e SHA-256

Trabalho Prático da disciplina de **Segurança de Sistemas** — Escola Politécnica / PUCRS

Implementação de assinatura digital em Python com a biblioteca [`cryptography`](https://cryptography.io): o programa gera um par de chaves RSA, assina uma mensagem e verifica a assinatura, mostrando que uma mensagem alterada é rejeitada.

## Integrantes

Grupo T310.G11 · Professor: Edson Ifarraguirre Moreno

- Arthur Santos
- Felipe Bento Bisotto
- Gabriel Moura
- Lucas de Fraga

## Links

- Vídeo: https://www.youtube.com/watch?v=PIuIlv87BRg
- Relatório: [docs/relatorio.pdf](docs/relatorio.pdf)
- Repositório: https://github.com/FelipeBisotto/assinatura-digital-rsa

---

## Sobre o projeto

Ao longo da disciplina foram estudados mecanismos que apoiam a privacidade, a integridade, a autenticidade e o não repúdio de mensagens: criptografia simétrica e assimétrica, funções hash, MAC/HMAC e assinaturas digitais. Este trabalho, de natureza prática, aborda a **assinatura digital**, um dos assuntos listados no enunciado.

Seguindo o que o enunciado pede para trabalhos práticos, o projeto:

- **implementa** o mecanismo de assinatura digital;
- **utiliza uma biblioteca existente** (`cryptography`);
- **demonstra o funcionamento** com exemplos (mensagem original e mensagem alterada);
- **explica o comportamento** do algoritmo (nesta página e no relatório).

## O que é assinatura digital

Uma assinatura digital é um valor calculado a partir de uma mensagem e da **chave privada** de quem assina, e que qualquer pessoa pode verificar com a **chave pública** correspondente. Ela garante:

| Garantia | Significado |
|---|---|
| **Autenticidade** | Só o dono da chave privada consegue gerar uma assinatura aceita pela chave pública. |
| **Integridade** | Qualquer alteração na mensagem, mesmo de um único bit, faz a verificação falhar. |
| **Não repúdio** | Como só quem assinou possui a chave privada, ele não pode negar a autoria. |

A assinatura **não** garante sigilo: a mensagem continua legível. Se for preciso confidencialidade, a mensagem deve ser cifrada separadamente.

## Como funciona

```mermaid
flowchart LR
    subgraph Assinar["Assinar (remetente)"]
        A[Documento] --> B[SHA-256<br/>hash de 32 bytes]
        B --> C[Chave privada<br/>RSA-PSS]
        C --> D[Assinatura<br/>256 bytes]
    end
    subgraph Verificar["Verificar (destinatário)"]
        E[Documento + assinatura] --> F[Chave pública<br/>recalcula o hash e confere]
        F --> G[VÁLIDA ou INVÁLIDA]
    end
    D -.-> E
```

1. **Hash:** calcula-se o hash SHA-256 da mensagem, um resumo de tamanho fixo. Assina-se o hash, e não a mensagem inteira, porque o RSA só opera sobre valores pequenos; assim é possível assinar arquivos de qualquer tamanho.
2. **Assinatura:** o hash é codificado com o esquema PSS e assinado com a chave privada RSA.
3. **Verificação:** quem recebe usa a chave pública para conferir se a assinatura corresponde ao hash da mensagem recebida. Se a mensagem tiver sido alterada, o hash muda e a verificação falha.

### Por que RSA-PSS

Na forma mais simples (RSA "de livro-texto"), a assinatura é `s = m^d mod n`. Essa forma é insegura: é determinística e tem a propriedade multiplicativa, que permite forjar a assinatura de `m1 · m2` a partir das assinaturas de `m1` e `m2`.

O **PSS** (*Probabilistic Signature Scheme*, padronizado no PKCS #1 / RFC 8017) acrescenta um valor aleatório (*salt*) antes da assinatura. Com isso, a propriedade multiplicativa deixa de ser explorável, e a mesma mensagem gera assinaturas diferentes a cada vez, todas válidas.

### Assinatura digital vs. HMAC

| | HMAC | Assinatura digital |
|---|---|---|
| Chaves | Uma chave secreta compartilhada | Par de chaves: privada e pública |
| Quem gera | Qualquer parte que tenha a chave | Somente o dono da chave privada |
| Quem verifica | Somente quem tem a chave secreta | Qualquer pessoa com a chave pública |
| Não repúdio | Não | Sim |

No HMAC as duas partes têm a mesma chave, então qualquer uma pode ter gerado a mensagem. Por isso só a assinatura digital oferece não repúdio.

---

## Estrutura do repositório

```
assinatura-digital-rsa/
├── assinatura.py        # implementação e demonstração
├── test_assinatura.py   # testes automatizados (unittest)
├── requirements.txt     # dependência: cryptography
├── docs/
│   └── relatorio.pdf    # relatório do trabalho
└── README.md
```

## O código

O arquivo [`assinatura.py`](assinatura.py) tem três funções principais:

| Função | O que faz |
|---|---|
| `gerar_chaves()` | Gera um par de chaves RSA de 2048 bits, com expoente público 65537. |
| `assinar(priv, msg)` | Calcula o hash SHA-256 da mensagem e assina com a chave privada, usando PSS. Gera uma assinatura de 256 bytes. |
| `verificar(pub, msg, sig)` | Confere a assinatura com a chave pública. Retorna `True` se for válida e `False` se a biblioteca lançar `InvalidSignature`. |

A função `main()` executa a demonstração:

1. gera o par de chaves;
2. assina a mensagem `Documento original`;
3. verifica a assinatura com a mensagem original;
4. verifica a mesma assinatura com a mensagem alterada `Documento alterado`.

O projeto usa uma biblioteca consolidada, como pede o enunciado, em vez de implementar o RSA à mão. Implementações caseiras de criptografia costumam ter falhas como ausência de *padding*, geração fraca de primos e vazamento de informação pelo tempo de execução.

## Requisitos

- Python 3.8 ou superior (testado com Python 3.13 e `cryptography` 50)

## Instalação

```bash
git clone https://github.com/FelipeBisotto/assinatura-digital-rsa.git
cd assinatura-digital-rsa
pip install -r requirements.txt
```

Opcionalmente, use um ambiente virtual antes de instalar:

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux / macOS
```

## Execução

```bash
python assinatura.py
```

Em alguns sistemas Linux e macOS, o comando é `python3`.

### Saída esperada

```
Assinatura: 0f4544839f6fc814ce8b5ce704cdde98da408374e5d136ccf3ade87ce40d8f55 ...
Mensagem original: VÁLIDA
Mensagem alterada: INVÁLIDA
```

- **Mensagem original: VÁLIDA** — a assinatura corresponde ao hash da mensagem.
- **Mensagem alterada: INVÁLIDA** — o texto mudou, o hash mudou, e a mesma assinatura deixa de conferir.

O valor da assinatura muda a cada execução, porque o par de chaves é gerado novamente e o PSS usa um *salt* aleatório.

## Testes

Os testes usam o `unittest`, que já vem com o Python:

```bash
python -m unittest -v
```

São 12 testes, todos passando:

| Propriedade | O que é testado |
|---|---|
| Funcionamento | Mensagem original é válida; chave de 2048 bits gera assinatura de 256 bytes; mensagem vazia e mensagem de 1 MB podem ser assinadas e verificadas |
| Integridade | São rejeitados: mensagem alterada, um único bit da mensagem alterado, byte adicionado ao fim, assinatura alterada e assinatura truncada |
| Autenticidade | São rejeitadas: verificação com a chave pública de outro par e assinatura feita com outra chave privada |
| Esquema PSS | Duas assinaturas da mesma mensagem são diferentes (salt aleatório), e ambas são válidas |

---

## Aplicações

- Certificados digitais da ICP-Brasil (e-CPF e e-CNPJ)
- Assinatura eletrônica de documentos pelo gov.br
- Nota Fiscal Eletrônica (NF-e)
- Atualizações de software e *commits* assinados no Git

## Limitações

- A assinatura prova que a mensagem foi assinada pelo dono de uma chave privada, mas não diz **quem** é esse dono. Se um atacante trocar a chave pública no caminho (*man-in-the-middle*), pode se passar por outra pessoa. Por isso existem os **certificados digitais**, emitidos por autoridades certificadoras, que ligam uma chave pública a uma identidade.
- A segurança depende do sigilo da chave privada. Se ela for comprometida, o certificado correspondente deve ser revogado.
- Neste projeto, as chaves existem apenas em memória durante a execução. Isso basta para a demonstração, mas um sistema real precisaria armazená-las de forma protegida.

## Referências

- STALLINGS, W. *Cryptography and Network Security: Principles and Practice*. 8. ed. Pearson, 2020.
- [RFC 8017 — PKCS #1: RSA Cryptography Specifications Version 2.2](https://www.rfc-editor.org/rfc/rfc8017)
- NIST. *FIPS 180-4 — Secure Hash Standard (SHS)*. 2015.
- NIST. *FIPS 186-5 — Digital Signature Standard (DSS)*. 2023.
- [Documentação da biblioteca cryptography](https://cryptography.io)
