#test to see if I can read the content of a file in Obsidian using Python
with open('/home/blajasp/Documentos/obsidian/myobsd/RPG/Ordem Paranormal/Personagens/Atena_Amaranto.md', 'r') as f:
    content = f.read()
    print(content)