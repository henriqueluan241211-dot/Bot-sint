#!/usr/bin/env python3
"""
Script de teste para validar a estrutura do bot
"""

import sys
import os

def test_imports():
    """Testa se todas as dependências estão instaladas"""
    print("🔍 Testando importações...")
    
    try:
        import telegram
        print("✅ telegram (python-telegram-bot) - OK")
    except ImportError:
        print("❌ telegram (python-telegram-bot) - FALHA")
        return False
    
    try:
        import qrcode
        print("✅ qrcode - OK")
    except ImportError:
        print("❌ qrcode - FALHA")
        return False
    
    try:
        import PIL
        print("✅ PIL (pillow) - OK")
    except ImportError:
        print("❌ PIL (pillow) - FALHA")
        return False
    
    return True


def test_bot_file():
    """Testa se o arquivo bot.py existe e é válido"""
    print("\n🔍 Testando arquivo bot.py...")
    
    if not os.path.exists('bot.py'):
        print("❌ bot.py não encontrado")
        return False
    
    print("✅ bot.py encontrado")
    
    try:
        with open('bot.py', 'r') as f:
            content = f.read()
            if 'def start' in content and 'def main' in content:
                print("✅ Funções principais encontradas")
                return True
            else:
                print("❌ Funções principais não encontradas")
                return False
    except Exception as e:
        print(f"❌ Erro ao ler bot.py: {e}")
        return False


def test_config_files():
    """Testa se os arquivos de configuração existem"""
    print("\n🔍 Testando arquivos de configuração...")
    
    files = {
        'requirements.txt': 'Dependências',
        '.env.example': 'Exemplo de variáveis de ambiente',
        'README.md': 'Documentação',
        '.gitignore': 'Git ignore'
    }
    
    all_ok = True
    for filename, description in files.items():
        if os.path.exists(filename):
            print(f"✅ {filename} ({description}) - OK")
        else:
            print(f"❌ {filename} ({description}) - FALHA")
            all_ok = False
    
    return all_ok


def test_qrcode_generation():
    """Testa a geração de QR Code"""
    print("\n🔍 Testando geração de QR Code...")
    
    try:
        import qrcode
        import io
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data("test_pix_key")
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        bio = io.BytesIO()
        img.save(bio, format='PNG')
        bio.seek(0)
        
        if bio.getbuffer().nbytes > 0:
            print("✅ QR Code gerado com sucesso")
            return True
        else:
            print("❌ QR Code vazio")
            return False
    
    except Exception as e:
        print(f"❌ Erro ao gerar QR Code: {e}")
        return False


def main():
    """Executa todos os testes"""
    print("=" * 50)
    print("🧪 TESTES DO BOT TELEGRAM")
    print("=" * 50)
    
    results = []
    
    results.append(("Importações", test_imports()))
    results.append(("Arquivo bot.py", test_bot_file()))
    results.append(("Arquivos de configuração", test_config_files()))
    results.append(("Geração de QR Code", test_qrcode_generation()))
    
    print("\n" + "=" * 50)
    print("📊 RESUMO DOS TESTES")
    print("=" * 50)
    
    for test_name, result in results:
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    print("\n" + "=" * 50)
    if all_passed:
        print("✅ TODOS OS TESTES PASSARAM!")
        print("\n📝 Próximos passos:")
        print("1. Configure o arquivo .env com seu BOT_TOKEN e PIX_KEY")
        print("2. Execute: python3 bot.py")
        print("3. Inicie uma conversa com seu bot no Telegram")
    else:
        print("❌ ALGUNS TESTES FALHARAM")
        print("\n📝 Verifique os erros acima e tente novamente")
    print("=" * 50)
    
    return 0 if all_passed else 1


if __name__ == '__main__':
    sys.exit(main())
