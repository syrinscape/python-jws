from collections import OrderedDict
import unittest

from Crypto.Hash import SHA512
from Crypto.PublicKey import RSA
from Crypto.Signature import PKCS1_v1_5

import jws


class Python35CompatibilityTests(unittest.TestCase):

    def test_rs512_signature_matches_text_wire_contract(self):
        head = OrderedDict((
            ("typ", "JWT"),
            ("alg", "RS512"),
        ))
        payload = OrderedDict((
            ("hash", "0123456789abcdef"),
            ("uuid", "test-device"),
        ))
        expected_signing_input = (
            "eyJ0eXAiOiAiSldUIiwgImFsZyI6ICJSUzUxMiJ9."
            "eyJoYXNoIjogIjAxMjM0NTY3ODlhYmNkZWYiLCAidXVpZCI6ICJ0ZXN0LWRldmljZSJ9"
        )
        private_key = RSA.generate(1024)

        signature = jws.sign(head, payload, private_key)
        signing_input = jws._signing_input(head, payload)
        raw_signature = jws.utils.from_base64(signature)

        self.assertEqual(signing_input, expected_signing_input)
        self.assertIsInstance(signing_input, str)
        self.assertIsInstance(signature, str)
        self.assertIsInstance(raw_signature, bytes)
        self.assertTrue(jws.verify(
            head,
            payload,
            signature,
            private_key.publickey(),
        ))
        self.assertTrue(PKCS1_v1_5.new(private_key.publickey()).verify(
            SHA512.new(signing_input.encode("UTF-8")),
            raw_signature,
        ))
