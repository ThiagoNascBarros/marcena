# Segurança

Só a versão mais recente da branch `main` recebe correções.

## Relatar uma falha

Na aba **Security** do repositório, escolha **Report a vulnerability**. Se o botão não aparecer, abra uma issue pedindo um contato privado, sem descrever a falha.

Diga o que encontrou, como reproduzir e qual versão usou.

## O que o Marcena faz na sua máquina

- Abre no Chrome o site indicado e salva fontes, logos, imagens e textos dele.
- Baixa pacotes do npm ao criar um projeto.
- Baixa e compila o ZONOS3-Mini, do GitHub e do Hugging Face, se você instalar a voz.
- Baixa do Hugging Face o modelo do faster-whisper na primeira transcrição.
- Serve a pasta do projeto em `127.0.0.1` durante a captura.

Falhas nesses passos fazem parte do escopo. Falhas nas próprias ferramentas devem ir para os projetos delas.
