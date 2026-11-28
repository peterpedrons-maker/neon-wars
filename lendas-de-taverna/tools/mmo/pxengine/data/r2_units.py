"""Inimigos humanoides da REGIAO 2 no motor chibi (mesmo nivel do heroi/Cripta/chefes).
Cada um tem silhueta de cabeca propria (hat R2HATS em chibi.py), paleta propria (pal) e arma/forma propria.
Usado por export_atlas.py (UNITS kind 'c') e por galeria_r2.py (conferencia)."""

SAND = dict(e='#f0e0c0', h='#c8a878', l='#8a6a48')
R2C = {
 'bandido_deserto': dict(cls='rogue', skin='bronze', hair='preto', eyes='castanho', hat='turbanveil', outfit='cloth', clothes='laranja', weapon='cimitarra', face_style='sly',
                         pal=dict(SAND, n='#d84a3a', x='#ffb0a0', R='#2a1a14', r='#4a3226', O='#3a2a1e', L='#5a4232')),
 'saqueador': dict(cls='warrior', skin='escura', hair='preto', hairstyle='mohawk', eyes='brasa', hat='bandana', outfit='mail', metal='ferro', clothes='bronze', weapon='machado',
                   tn_off=1, bulk=1, face_style='brute', pal=dict(r='#c83a2a')),
 'atirador_deserto': dict(cls='archer', skin='bronze', hair='preto', eyes='verde', hat='turbanveil', outfit='cloth', clothes='verde', weapon='arco_curto', face_style='cold',
                          pal=dict(e='#e8e0c8', h='#a8a078', l='#6a6448', n='#3a8a4a', x='#a0e0a0', T='#5a5a32', t='#8a8a4a', M='#3a3a22')),
 'cultista_sol': dict(cls='mage', skin='palida', hair='g_zumbi', eyes='dourado', hat='sunhood', outfit='robe', clothes='dourado', weapon='cajado_fogo', face_style='cold',
                      pal=dict(R='#8a5a18', r='#d8a030', O='#d8a030', L='#f8d870', U='#d8a030', u='#f8d870', V='#8a5a18', n='#ff8a20', x='#fff0a0', E='#ffd860', H='#d07818')),
 'mumia_solar': dict(cls='warrior', skin='mumia', hair='g_osso', hairstyle='bald', eyes='brasa', hat='nemes', outfit='cloth', clothes='branco', noweapon=1, arms_fwd=1,
                     face_style='hollow', shape=dict(wraps=1), pal=dict(v='#2a5ab8', n='#ff3a3a', T='#c8b890', t='#e8dcc0', M='#9a8a68')),
 'kobold': dict(cls='rogue', skin='kobold', hair='g_rato', hairstyle='bald', eyes='amarelo', hat='kobold', outfit='cloth', clothes='bronze', weapon='machado', tn_off=-1,
                face_style='sly', pal=dict(U='#a8743a', u='#e0b060', V='#5a3a1c', n='#ffb030', x='#fff6b0')),
 'anao_renegado': dict(cls='warrior', skin='clara', hair='ruivo', eyes='azul', hat='dwarf', outfit='mail', metal='negro', clothes='preto', weapon='martelo_guerra', tn_off=-1,
                       bulk=1, face_style='brute'),
 'golem_pedra': dict(cls='warrior', skin='rocha', hair='g_pedra', hairstyle='bald', eyes='azul', hat='golem', outfit='cloth', clothes='preto', noweapon=1, tn_off=2, bulk=1,
                     face_style='hollow', shape=dict(fists=1, eyeglow='W'), pal=dict(T='#6e5440', t='#8a6c50', M='#4a3828', Q='#6e5440', q='#8a6c50', j='#4a3828')),
 'golem_sal': dict(cls='warrior', skin='sal', hair='g_pedra', hairstyle='bald', eyes='azul', hat='golem_sal', outfit='cloth', clothes='branco', noweapon=1, tn_off=2, bulk=1,
                   face_style='hollow', shape=dict(fists=1, eyeglow='d'), pal=dict(T='#98a8c4', t='#c4d0e0', M='#6a7a98', i='#f4fdff', v='#6ac0f0', Q='#98a8c4', q='#c4d0e0', j='#6a7a98')),
 'golem_magma': dict(cls='warrior', skin='magma', hair='g_pedra', hairstyle='bald', eyes='brasa', hat='golem_magma', outfit='cloth', clothes='preto', noweapon=1, tn_off=2,
                     bulk=1, face_style='hollow', shape=dict(fists=1, eyeglow='x'), pal=dict(n='#ff6a10', x='#ffe060', T='#2a2026', t='#4a3a3e', M='#1a1418', Q='#2a2026', q='#4a3a3e', j='#ff6a10')),
 'cav_negro': dict(cls='warrior', skin='palida', hair='preto', eyes='vermelho', hat='blackhelm', outfit='mail', metal='negro', clothes='preto', weapon='espada_sombria', bulk=1,
                   tn_off=1, face_style='cold', shape=dict(shield=1), pal=dict(n='#ff3a2a', x='#ffb0a0', T='#5a1418', f='#b02a2a', E='#c83a3a', H='#6a1818')),
 'armadura': dict(cls='warrior', skin='fantasma', hair='g_fantasma', eyes='azul', hat='hauntedhelm', outfit='mail', metal='aco', clothes='azul', weapon='espada_longa', bulk=1,
                  face_style='cold', pal=dict(n='#40d8ff', x='#d8faff', i='#c8f4ff', v='#40a8e0')),
 'mago_batalha': dict(cls='mage', skin='clara', hair='castanho', eyes='violeta', hat='magehood', outfit='mail', metal='ouro', clothes='vermelho', weapon='cajado_fogo',
                      face_style='cold', pal=dict(R='#4a1414', r='#8a2a2a', O='#8a2a2a', L='#c84a3a', U='#8a2a2a', u='#c84a3a', V='#4a1414', n='#ff4a2a', x='#ffd0a0')),
 'imp': dict(cls='rogue', skin='imp', hair='g_rato', hairstyle='bald', eyes='amarelo', hat='imp', outfit='cloth', clothes='preto', weapon='adaga_sangue', weapon2='adaga_sangue',
             tn_off=-1, wings=1, face_style='sly', pal=dict(I='#3a1a1a', J='#1a0a0a', T='#6a1414', t='#a02a20', M='#3a0a0a')),
 'troll_mesas': dict(cls='warrior', skin='troll', hair='preto', hairstyle='mohawk', eyes='amarelo', hat='ogre2', outfit='cloth', clothes='bronze', weapon='maca_ferro',
                     tn_off=3, hdy_off=2, bulk=1, face_style='brute', shape=dict(fists=1)),
 'ogro_deserto': dict(cls='warrior', skin='ogro', hair='preto', hairstyle='bald', eyes='brasa', hat='ogreturban', outfit='mail', metal='ferro', clothes='laranja', weapon='machado',
                      tn_off=2, hdy_off=1, bulk=1, face_style='brute', pal=dict(SAND, n='#c83a2a', x='#ffb050')),
}
# CHEFE da Regiao 2: Tita de Magma (Vale das Forjas Mortas)
R2C['tita'] = dict(cls='warrior', skin='magma', hair='g_pedra', hairstyle='bald', eyes='brasa', hat='tita', outfit='mail', metal='negro', clothes='preto', weapon='martelo_magma',
                   tn_off=3, hdy_off=1, bulk=1, face_style='hollow', shape=dict(eyeglow='x'), pal=dict(n='#ff6a10', x='#ffe060', I='#6a5a7a', J='#2a2230', y='#3a2e36', o='#2a2026', T='#2a2026', t='#4a3a3e', M='#1a1418', Q='#ff6a10', q='#ffb040'))
# estilos de animacao (chibi_anim3): attack slash|smash|jab|cast, hurt flinch|stagger|stoic, death fall|topple|crumble|dissolve|tumble
R2ANIM = {
 'bandido_deserto': dict(attack='slash', hurt='stagger', death='tumble'), 'saqueador': dict(attack='smash', hurt='stoic', death='topple'),
 'atirador_deserto': dict(hurt='stagger', death='fall'), 'cultista_sol': dict(attack='cast', hurt='stagger', death='dissolve'),
 'mumia_solar': dict(attack='smash', hurt='stoic', death='dissolve'), 'kobold': dict(attack='jab', hurt='stagger', death='tumble'),
 'anao_renegado': dict(attack='smash', hurt='stoic', death='topple'), 'golem_pedra': dict(attack='jab', hurt='stoic', death='crumble'),
 'golem_sal': dict(attack='jab', hurt='stoic', death='crumble'), 'golem_magma': dict(attack='jab', hurt='stoic', death='dissolve'),
 'cav_negro': dict(attack='slash', hurt='stoic', death='topple'), 'armadura': dict(attack='slash', hurt='stoic', death='crumble'),
 'mago_batalha': dict(attack='cast', hurt='stagger', death='fall'), 'imp': dict(attack='jab', hurt='stagger', death='dissolve'),
 'tita': dict(attack='smash', hurt='stoic', death='dissolve'),
 'troll_mesas': dict(attack='smash', hurt='stoic', death='topple'), 'ogro_deserto': dict(attack='smash', hurt='stoic', death='topple'),
}
