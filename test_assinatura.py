import unittest

from assinatura import gerar_chaves, assinar, verificar


class TestAssinatura(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.priv, cls.pub = gerar_chaves()
        cls.msg = b"Documento original"
        cls.sig = assinar(cls.priv, cls.msg)

    # Funcionamento básico

    def test_mensagem_original_valida(self):
        self.assertTrue(verificar(self.pub, self.msg, self.sig))

    def test_tamanho_da_chave_e_da_assinatura(self):
        self.assertEqual(self.priv.key_size, 2048)
        self.assertEqual(len(self.sig), 256)  # 2048 bits = 256 bytes

    def test_mensagem_vazia(self):
        sig = assinar(self.priv, b"")
        self.assertTrue(verificar(self.pub, b"", sig))

    def test_mensagem_grande(self):
        msg = b"A" * 1_000_000  # 1 MB: o hash tem tamanho fixo, então funciona
        sig = assinar(self.priv, msg)
        self.assertTrue(verificar(self.pub, msg, sig))

    # Integridade

    def test_mensagem_alterada_invalida(self):
        self.assertFalse(verificar(self.pub, b"Documento alterado", self.sig))

    def test_alteracao_de_um_unico_byte_invalida(self):
        alterada = bytearray(self.msg)
        alterada[0] ^= 0x01
        self.assertFalse(verificar(self.pub, bytes(alterada), self.sig))

    def test_byte_adicionado_invalido(self):
        self.assertFalse(verificar(self.pub, self.msg + b" ", self.sig))

    def test_assinatura_alterada_invalida(self):
        sig = bytearray(self.sig)
        sig[0] ^= 0x01
        self.assertFalse(verificar(self.pub, self.msg, bytes(sig)))

    def test_assinatura_truncada_invalida(self):
        self.assertFalse(verificar(self.pub, self.msg, self.sig[:-1]))

    # Autenticidade

    def test_chave_publica_de_outro_par_invalida(self):
        _, outra_pub = gerar_chaves()
        self.assertFalse(verificar(outra_pub, self.msg, self.sig))

    def test_assinatura_feita_com_outra_chave_privada_invalida(self):
        outra_priv, _ = gerar_chaves()
        sig = assinar(outra_priv, self.msg)
        self.assertFalse(verificar(self.pub, self.msg, sig))

    # Esquema PSS

    def test_assinaturas_diferentes_para_a_mesma_mensagem(self):
        # O PSS usa um salt aleatório, então cada assinatura é diferente,
        # mas todas são válidas.
        sig2 = assinar(self.priv, self.msg)
        self.assertNotEqual(self.sig, sig2)
        self.assertTrue(verificar(self.pub, self.msg, sig2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
