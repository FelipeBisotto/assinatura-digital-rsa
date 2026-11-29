from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

PSS = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH)


def gerar_chaves():
    """Gera um par de chaves RSA de 2048 bits."""
    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return priv, priv.public_key()


def assinar(priv, msg):
    """Calcula o hash SHA-256 da mensagem e assina com a chave privada."""
    return priv.sign(msg, PSS, hashes.SHA256())


def verificar(pub, msg, sig):
    """Retorna True se a assinatura for válida para a mensagem e a chave pública."""
    try:
        pub.verify(sig, msg, PSS, hashes.SHA256())
        return True
    except InvalidSignature:
        return False


def main():
    # 1. Gerar o par de chaves
    priv, pub = gerar_chaves()

    # 2. Assinar a mensagem com a chave privada
    msg = b"Documento original"
    sig = assinar(priv, msg)
    print("Assinatura:", sig.hex()[:64], "...")

    # 3. Verificar a mensagem original com a chave pública
    print("Mensagem original:", "VÁLIDA" if verificar(pub, msg, sig) else "INVÁLIDA")

    # 4. Verificar uma mensagem alterada com a mesma assinatura
    alterada = b"Documento alterado"
    print("Mensagem alterada:", "VÁLIDA" if verificar(pub, alterada, sig) else "INVÁLIDA")


if __name__ == "__main__":
    main()
