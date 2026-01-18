# ba_meta require api 9

from __future__ import annotations
import bascenev1 as bs
import random
import datetime
import time
from bascenev1._gameactivity import GameActivity
from bascenev1lib.actor.spaz import Spaz
from bascenev1lib.actor.spazfactory import SpazFactory

def cum(spaz: Spaz, msg: bs.HitMessage) -> None:
    if not spaz.node or getattr(spaz, "_dead", False):
        return


    def die(node: bs.Node) -> None:
        if not node:
            return

        pos = node.position

        # Variación de rojo
        r = random.uniform(0.55, 1.0)
        g = random.uniform(0.0, 0.12)
        b = random.uniform(0.0, 0.09)

        size = random.uniform(0.15, 0.34)

        loc = bs.newnode(
            'locator',
            attrs={
                'shape': 'circle',
                'position': (pos[0], pos[1] - 0.09 + 0.09 * (random.random() - 0.5), pos[2]),
                'size': [size],
                'color': (r, g, b),
                'opacity': 1.0,
                'draw_beauty': False,
                'additive': False
            }
        )

        bs.animate(loc, 'opacity', {0: 1.0, 3: 1.0, 6: 0.0})
        bs.timer(6.2, loc.delete)

        bs.animate(node, 'mesh_scale', {0: node.mesh_scale, 0.1: 0})
        bs.timer(0.25, node.delete)

        # bs.animate_array(loc, 'position', 3, {0: pos, 0.1: (pos[0] + 4, pos[1] - 0.15, pos[2])})

    # Material sin colisión
    mat = bs.Material()
    mat.add_actions(actions=('modify_part_collision', 'collide', False))
    mat.add_actions(actions=('modify_part_collision', 'physical', False))

    drops = random.randint(5, 10)

    for _ in range(drops):
        pos = spaz.node.position

        spread_x = random.uniform(-0.55, 0.55)
        spread_z = random.uniform(-0.55, 0.55)

        vel = (
            random.uniform(-1.0, 1.0) + msg.velocity[0] * 2, # <-- Velocidad agregada
            random.uniform(0.3, 1.0) + msg.velocity[1] * 1, # <-- Velocidad agregada
            random.uniform(-1.0, 1.0) + msg.velocity[2] * 2 # <-- Velocidad agregada
        )

        drop_scale = random.uniform(0.08, 0.32)

        node = bs.newnode(
            'prop',
            owner=spaz.node,
            attrs={
                'body': 'sphere',
                'position': (pos[0] + spread_x, pos[1] + 0.55, pos[2] + spread_z),
                'velocity': vel,
                'mesh': bs.getmesh('frostyPelvis'),
                'mesh_scale': drop_scale,
                'shadow_size': 0.0,
                'gravity_scale': 1.0,
                'color_texture': bs.gettexture("bonesColorMask"),
                'materials': [mat]
            }
        )

        bs.timer(random.uniform(0.25, 0.45), bs.CallStrict(die, node))



# HOOK DE DAÑO

_original_handle = Spaz.handlemessage

def handlemessage(self, msg):
    if isinstance(msg, bs.HitMessage):
        cum(self, msg) # <-- Agregue msg
    return _original_handle(self, msg)

Spaz.handlemessage = handlemessage


class SetupTextUI:
    def __init__(self) -> None:
        activity = bs.getactivity()
        with activity.context:

            # Texto de fecha y la hora
            self.time_text = bs.newnode(
                'text',
                attrs={
                    'text': self.get_time_date(),
                    'scale': 0.75,
                    'position': (15, 15),
                    'h_attach': 'left',
                    'v_attach': 'bottom',
                    'color': (0.7, 0.7, 0.7)
                }
            )

            # canal de YT
            self.battle = bs.newnode(
                'text',
                attrs={
                    'text': 'GalletaBS',
                    'scale': 0.85,
                    'shadow': 0.5,
                    'position': (51.5, 83),
                    'h_attach': 'left',
                    'v_attach': 'bottom',
                    'color': (1, 1, 1)
                }
            )

            # Imagen del logo de Discord
            self.discord_icon = bs.newnode(
                'image',
                attrs={
                    'texture': bs.gettexture('discordLogo'),
                    'position': (33, 68),  
                    'scale': (35, 35),     
                    'color': (0.4,0.4,1),
                    'attach': 'bottomLeft'
                }
            )

            self.discord_icon = bs.newnode(
                'image',
                attrs={
                    'texture': bs.gettexture('buttonSquare'),
                    'position': (34, 97.5),  
                    'scale': (36, 27),     
                    'color': (1.8,0,0),
                    'attach': 'bottomLeft'
                }
            )
            self.discord_icon = bs.newnode(
                'image',
                attrs={
                    'texture': bs.gettexture('nextLevelIcon'),
                    'position': (34, 97),  
                    'scale': (28, 30),     
                    'color': (1.5,1.5,1.5),
                    'attach': 'bottomLeft'
                }
            )

            # Texto junto al logo
            self.discord_text = bs.newnode(
                'text',
                attrs={
                    'text': '       Únete al Discord\nCon el boton de stats',
                    'scale': 0.75,
                    'shadow': 0,
                    'position': (15.1, 58),
                    'h_attach': 'left',
                    'v_attach': 'bottom',
                    'color': (0.40, 0.40, 1.2)
                }
            )


            bs.timer(1, self.update_time, repeat=True)

    def get_time_date(self):
        return datetime.datetime.utcfromtimestamp(
            time.time() - 4 * 3600
        ).strftime("%Y-%m-%d %H:%M:%S")

    def update_time(self):
        if self.time_text:
            self.time_text.text = self.get_time_date()# ------------------------------

# ba_meta export babase.Plugin
class ByDeveloper(bs.Plugin):

    def on_app_running(self) -> None:
        old = GameActivity.on_begin

        def new(self) -> None:
            old(self)


            SetupTextUI()

            activity = bs.getactivity()

        GameActivity.on_begin = new

        