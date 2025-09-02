import PySimpleGUI as psg
import conversor

frame_layout = [
    [psg.Radio('Celsius -> Fahrenheit', 'GRUPO', default=True, key='cel_fah', enable_events=True)],
    [psg.Radio('Fahrenheit -> Celsius', 'GRUPO', key='fah_cel', enable_events=True)]
]

layout = [
    [psg.Text('Informe a temperatura em ºC: ', key='rotulo'), 
     psg.InputText(key='temp'), 
     psg.Frame('Opções: ', layout=frame_layout)],
    [psg.Text('', key='resultado')],
    [psg.Button('Converter'), psg.Button('Limpar')],
]

janela = psg.Window('Conversor', layout)

while True:
    evento, valor = janela.read()

    if evento == psg.WIN_CLOSED or evento == 'Exit':
        break
    
    elif evento == 'cel_fah':
        janela['rotulo'].update('Informe a temperatura em ºC: ')
    
    elif evento == 'fah_cel':
        janela['rotulo'].update('Informe a temperatura em ºF: ')

    elif evento == 'Limpar':
        janela['temp'].update('')
        janela['temp'].set_focus()

    elif evento == 'Converter':
        try:
            temp_input = float(valor['temp'])
            if valor['cel_fah']:
                fah = conversor.cel_fah(temp_input)
                janela['resultado'].update('{:.2f} ºF'.format(fah))
            elif valor['fah_cel']:
                cel = conversor.fah_cel(temp_input)
                janela['resultado'].update('{:.2f} ºC'.format(cel))
        except ValueError:
            janela['resultado'].update('Digite um valor numérico válido!')

janela.close()
