# Guia-from-youtube
Guia pelo YouTube 

## Integração Elgin i9

Este repositório contém scripts em Python para enviar comandos de impressão direto para a impressora Elgin i9 usando comandos ESC/POS.

### Arquivos

* `printer_integration.py` - Script para conectar na impressora via rede Ethernet/IP (padrão: 192.168.10.200).
* `printer_integration_usb.py` - Script para conectar na impressora via USB/COM (padrão: COM1 no Windows).

### Como compilar para .exe (Windows)

Como as impressoras geralmente são conectadas a máquinas Windows e precisam de um executável fácil de usar, preparamos um arquivo em lote (`.bat`) que vai instalar as dependências necessárias e compilar o código em arquivos `.exe`.

1.  Certifique-se de ter o **Python** instalado na sua máquina Windows e adicionado ao `PATH`.
2.  Dê um duplo clique no arquivo `build_exe.bat`.
3.  Ele irá instalar o `pyinstaller` e o `pyserial` usando o `pip`, e então compilar ambos os scripts.
4.  Após a conclusão, você encontrará os arquivos `.exe` prontos para uso dentro da nova pasta `dist` que será criada.

### Personalizando as configurações

Antes de compilar, abra os arquivos Python (`.py`) em um editor de texto e certifique-se de que o Endereço IP (para a versão Ethernet) ou a porta COM (para a versão USB) correspondem à configuração real da sua impressora.
