from django.shortcuts import render
import random
import string


def index(request):
    senha_gerada = ''

    if request.method == 'POST':
        tamanho = int(request.POST.get('tamanho', 8))
        incluir_especiais = request.POST.get('incluir_especiais') == 'on'

        # Define os caracteres disponíveis
        caracteres = string.ascii_letters + string.digits

        if incluir_especiais:
            caracteres += string.punctuation

        # Gera a senha
        senha_gerada = ''.join(random.choice(caracteres)
                               for _ in range(tamanho))

    return render(request, 'gerador/index.html', {'senha': senha_gerada})
