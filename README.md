# Gerador de assinatura de e-mail

Assinatura de e-mail em HTML com tema de motos (vermelho, branco, cinza e preto) e um script em Python que gera as artes.

![Prévia da assinatura](sig-esquerda.png)

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `assinatura.html` | Assinatura principal (500×140) |
| `assinatura-resposta.html` | Versão curta, só texto, para respostas e encaminhamentos |
| `gerar-imagens.py` | Gera `sig-esquerda.png`, `sig-direita.png` e `sig-icones.png` |
| `logo.png` | Logo usado pelo gerador (troque pelo seu) |

## Como usar

1. Troque `logo.png` pelo logo da sua empresa (de preferência com fundo branco).
2. Se quiser, mude as cores no topo de `gerar-imagens.py` e rode:

   ```bash
   pip install pillow
   python gerar-imagens.py
   ```

3. Abra `assinatura.html` num editor de texto e procure por `>>> EDITE AQUI` para trocar nome, cargo, WhatsApp, site e Instagram.
4. Hospede as imagens (site da empresa, Imgur etc.) e troque o `src` de cada imagem pelo link público.
5. Cole o HTML no campo de assinatura do seu programa de e-mail (Outlook, Thunderbird, Gmail).

## Requisitos

- Python 3 com [Pillow](https://pypi.org/project/pillow/)
- Windows (o gerador usa a fonte de ícones Segoe MDL2, que vem com o sistema)

## Licença

[MIT](LICENSE)
