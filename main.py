import sympy
import math
import gradio as gr


def extended_gcd(a, b):
    if b == 0:
        return (1, 0, a)

    x1, y1, gcd = extended_gcd(b, a % b)

    x = y1
    y = x1 - (a // b) * y1

    return (x, y, gcd)


def mod_inverse(a, m):
    x, y, gcd = extended_gcd(a, m)

    if gcd != 1:
        raise Exception("Modular inverse does not exist")

    return x % m



def generate_keys():
    p = sympy.randprime(1000, 5000)
    q = sympy.randprime(1000, 5000)

    while p == q:
        q = sympy.randprime(1000, 5000)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537

    while math.gcd(e, phi) != 1:
        e += 2

    d = mod_inverse(e, phi)

    return n, e, d

n, e, d = generate_keys()



def encrypt(text):
    encrypted_numbers = []

    for char in text:
        m = ord(char)

        cipher = pow(m, e, n)

        encrypted_numbers.append(str(cipher))

    return " ".join(encrypted_numbers)


def decrypt(cipher_text):
    try:
        cipher_numbers = cipher_text.strip().split()

        decrypted_text = ""

        for num in cipher_numbers:
            cipher = int(num)
            m = pow(cipher, d, n)

            decrypted_text += chr(m)

        return decrypted_text

    except Exception as ex:
        return f"Error: {str(ex)}"



with gr.Blocks() as demo:

    gr.Markdown("# RSA Encryption and Decryption")

    gr.Markdown(
        """
        - Public Key: (e, n)
        - Private Key: (d, n)
        """
    )

    with gr.Tab("Encrypt"):

        input_text = gr.Textbox(
            lines=5,
            label="Enter Plain Text"
        )

        encrypted_output = gr.Textbox(
            lines=5,
            label="Encrypted Cipher Text"
        )

        encrypt_button = gr.Button("Encrypt")

        encrypt_button.click(
            fn=encrypt,
            inputs=input_text,
            outputs=encrypted_output
        )

    with gr.Tab("Decrypt"):

        cipher_input = gr.Textbox(
            lines=5,
            label="Enter Cipher Text"
        )

        decrypted_output = gr.Textbox(
            lines=5,
            label="Decrypted Plain Text"
        )

        decrypt_button = gr.Button("Decrypt")

        decrypt_button.click(
            fn=decrypt,
            inputs=cipher_input,
            outputs=decrypted_output
        )

    gr.Markdown("## Generated RSA Keys")

    public_key_box = gr.Textbox(
        value=f"Public Key (e, n): ({e}, {n})",
        interactive=False,
        label="Public Key"
    )

    private_key_box = gr.Textbox(
        value=f"Private Key (d, n): ({d}, {n})",
        interactive=False,
        label="Private Key"
    )

# Launch app
demo.launch()