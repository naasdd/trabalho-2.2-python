# Trabalho M2.2 – Esteganografia em Imagens

## Descrição
Este trabalho implementa esteganografia em imagens PNG, permitindo **esconder e recuperar mensagens** usando o **último bit da cor vermelha** de cada pixel.

A implementação utiliza obrigatoriamente as funções fornecidas:

- `gerar_mensagem(mensagem)` → converte uma string em lista de bits.  
- `converter_mensagem(saida)` → converte lista de bits de volta em string.

## Como funciona
1. A mensagem de texto é convertida em bits usando `gerar_mensagem()`.  
2. Cada bit é inserido no **último bit do canal vermelho** de cada pixel da imagem:
   - 0 → valor par  
   - 1 → valor ímpar  
3. Para recuperar a mensagem, o código lê o último bit do canal vermelho de cada pixel e reconstrói o texto usando `converter_mensagem()`.

## Arquivos
- `main.py` → código Python do trabalho.  
- `imagem.png` → imagem original (deve estar na mesma pasta que o script).  
- `imagem_codificada.png` → imagem resultante com a mensagem escondida.

## Como rodar
1. Instalar dependências:
```bash
pip install opencv-python numpy
```
2. Colocar `imagem.png` na mesma pasta que o script.  
3. Executar:
```bash
python main.py
```
4. O terminal mostrará algo como:
```text
Mensagem original: Teste 123
Mensagem decodificada: Teste 123
```
5. `imagem_codificada.png` será gerada na mesma pasta.

## Observações
- Apenas o canal vermelho é alterado, então a imagem praticamente não muda visualmente.  
- O tamanho da mensagem é limitado pelo número de pixels da imagem.  
- O código foi testado e funciona para qualquer texto em ASCII.
