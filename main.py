import cv2 as cv
import numpy as np

def bitfield(n):
    return [int(digit) for digit in bin(n)[2:]]

def gerar_mensagem(mensagem):
    lista = []
    for m in mensagem:
        val = ord(m)
        bits = bitfield(val)
        if len(bits) < 8:
            for a in range(8 - len(bits)):
                bits.insert(0, 0)
        lista.append(bits)
    arr = np.array(lista)
    arr = arr.flatten()
    return arr

def converter_mensagem(saida):
    bits = np.array(saida)
    mensagem_out = ''
    bits = bits.reshape((int(len(saida) / 8), 8))
    for b in bits:
        soma = 0
        for i in range(8):
            soma += b[i] * (2 ** (7 - i))
        mensagem_out += chr(soma)
    return mensagem_out

def esconder_bits(imagem, lista_bits):
    img_copia = imagem.copy()
    idx = 0
    for linha in range(img_copia.shape[0]):
        for coluna in range(img_copia.shape[1]):
            if idx >= len(lista_bits):
                return img_copia
            vermelho = img_copia[linha, coluna, 2]
            bit = lista_bits[idx]
            if (vermelho % 2) != bit:
                if vermelho == 255:
                    vermelho -= 1
                else:
                    vermelho += 1
            img_copia[linha, coluna, 2] = vermelho
            idx += 1
    return img_copia

def extrair_bits(imagem):
    bits = []
    for linha in range(imagem.shape[0]):
        for coluna in range(imagem.shape[1]):
            vermelho = imagem[linha, coluna, 2]
            bits.append(vermelho % 2)
    return bits

# ===========================
# TESTE DO PROGRAMA
# ===========================

texto = "Teste 123"
bits = gerar_mensagem(texto)
print("Mensagem original:", texto)

img = cv.imread("imagem.png")
img_codificada = esconder_bits(img, bits)
cv.imwrite("imagem_codificada.png", img_codificada)

bits_extraidos = extrair_bits(img_codificada)[:len(bits)]
mensagem_decodificada = converter_mensagem(bits_extraidos)
print("Mensagem decodificada:", mensagem_decodificada)
