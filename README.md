# Assinatura Digital

Trabalho Prático — Segurança de Sistemas (Escola Politécnica / PUCRS)

## Integrantes

Grupo T310.G11 · Professor: Edson Ifarraguirre Moreno

- Arthur Santos
- Felipe Bento Bisotto
- Gabriel Moura
- Lucas de Fraga

## Links

- Vídeo: LINK DO VÍDEO NO YOUTUBE
- Repositório: https://github.com/FelipeBisotto/assinatura-digital-rsa

## Contexto

A assinatura digital é um dos mecanismos de segurança estudados na disciplina. Ela garante:

- **Autenticidade**: a mensagem foi assinada pelo dono da chave privada.
- **Integridade**: a mensagem não foi alterada depois de assinada.
- **Não repúdio**: quem assinou não pode negar a autoria, pois só ele possui a chave privada.

Funcionamento:

1. Calcula-se o hash (SHA-256) da mensagem.
2. O hash é assinado com a **chave privada** do remetente.
3. Qualquer pessoa verifica a assinatura com a **chave pública** correspondente. Se a mensagem for alterada, o hash muda e a verificação falha.

Este projeto usa RSA de 2048 bits com o esquema de assinatura PSS e SHA-256, implementados pela biblioteca [`cryptography`](https://cryptography.io).

## Requisitos

- Python 3.8 ou superior (testado com Python 3.13 e cryptography 50)

## Instalação

```bash
pip install -r requirements.txt
```

## Execução

```bash
python assinatura.py
```

## O que o programa faz

1. Gera um par de chaves RSA (privada e pública).
2. Assina a mensagem `Documento original` com a chave privada.
3. Verifica a assinatura da mensagem original com a chave pública.
4. Verifica a mesma assinatura contra uma mensagem alterada (`Documento alterado`).

## Saída esperada

```
Assinatura: 3f9a1c... ...
Mensagem original: VÁLIDA
Mensagem alterada: INVÁLIDA
```

O valor da assinatura muda a cada execução, porque o par de chaves é gerado novamente e o esquema PSS usa um valor aleatório (salt).

## Testes

Os testes usam o `unittest`, que já vem com o Python:

```bash
python -m unittest -v
```

| Propriedade | O que é testado |
|---|---|
| Funcionamento | Mensagem original é válida; chave de 2048 bits gera assinatura de 256 bytes; mensagem vazia e mensagem de 1 MB podem ser assinadas |
| Integridade | Mensagem alterada, um único byte alterado, byte adicionado, assinatura alterada e assinatura truncada são rejeitados |
| Autenticidade | Verificar com a chave pública de outro par e assinar com outra chave privada são rejeitados |
| Esquema PSS | Duas assinaturas da mesma mensagem são diferentes (salt aleatório), mas ambas são válidas |
