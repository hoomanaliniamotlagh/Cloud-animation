import bpy, math, os
from mathutils import Vector
from math import sin, cos, pi
OUT=os.path.abspath('models');os.makedirs(OUT,exist_ok=True)
def reset():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
def mat(name,c,metal=0,rough=.5):
    m=bpy.data.materials.new(name); m.diffuse_color=(*c,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
    return m
yellow=mat('Safety ochre',(.94,.52,.045),.15,.37)
dark=mat('Charcoal steel',(.065,.085,.10),.55,.46)
steel=mat('Machined steel',(.32,.38,.41),.8,.31)
rubber=mat('Track steel dark',(.105,.115,.12),.65,.67)
glass=mat('Blue smoked glazing',(.065,.21,.27),.35,.19)
white=mat('Cab paint',(.75,.77,.70),.2,.44)
brick=mat('Refractory ceramic',(.48,.31,.18),0,.84)
orange=mat('Molten metal',(.98,.22,.018),.45,.25)
p=orange.node_tree.nodes.get('Principled BSDF');p.inputs['Emission Color'].default_value=(1,.11,.008,1);p.inputs['Emission Strength'].default_value=1.5
def group(name,parent=None,loc=(0,0,0)):
    o=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(o);o.parent=parent;o.location=loc;return o
def finish(o,n,p,loc,m):
    o.name=n;o.parent=p;o.location=loc;o.data.materials.append(m);return o
def box(n,p,loc,d,m,bevel=.025,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    finish(o,n,p,loc,m)
    if rot:o.rotation_euler=rot
    if bevel:
        mod=o.modifiers.new('Rounded steel edges','BEVEL');mod.width=min(bevel,min(d)*.19);mod.segments=2
        mod=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    return o
def cyl(n,p,loc,r,depth,m,axis=(0,0,1),verts=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=depth)
    o=finish(bpy.context.object,n,p,loc,m);o.rotation_quaternion=Vector(axis).to_track_quat('Z','Y');o.rotation_mode='QUATERNION';return o
def beam(n,p,a,b,w,h,m):
    a,b=Vector(a),Vector(b);d=b-a;o=box(n,p,(a+b)/2,(w,h,d.length),m,.07);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');return o
def rod(n,p,a,b,r,m):
    a,b=Vector(a),Vector(b);return cyl(n,p,(a+b)/2,r,(b-a).length,m,b-a)
def mesh(n,p,loc,vs,fs,m):
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);me.update();o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);return finish(o,n,p,loc,m)
def hydraulic(n,p,a,b,r):
    a,b=Vector(a),Vector(b);v=b-a;g=group(n,p,a);g.rotation_mode='QUATERNION';g.rotation_quaternion=v.to_track_quat('Z','Y')
    L=v.length;cyl(n+'_barrel',g,(0,0,L*.29),r,L*.58,dark);cyl(n+'_rod',g,(0,0,L*.72),r*.53,L*.53,steel);return g
def save(name):
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{name}.glb',export_format='GLB',export_apply=True,export_yup=True,export_animations=False,export_extras=True)
green=mat('Farm green',(.18,.36,.19),.25,.48)
cream=mat('Insulated white',(.89,.88,.81),.15,.42)
concrete=mat('Concrete',(.47,.48,.43),0,.87)
brown=mat('Coat russet',(.30,.115,.045),0,.68)
tan=mat('Muzzle',(.58,.34,.19),0,.64)
red=mat('Food red',(.48,.07,.045),0,.6)
leaf=mat('Leaf',(.08,.38,.09),0,.6)
grain=mat('Grain',(.78,.58,.23),0,.9)
def ball(n,p,loc,scale,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8);o=finish(bpy.context.object,n,p,loc,m);o.scale=scale
    for f in o.data.polygons:f.use_smooth=True
    return o
def hopper(n,p,loc,upper,lower,h,m):
    ux,uy=upper;lx,ly=lower
    v=[(sx*x/2,sy*y/2,z) for z,x,y in [(0,lx,ly),(h,ux,uy)] for sx,sy in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    o=mesh(n,p,loc,v,[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],m)
    o.modifiers.new('Sheet thickness','SOLIDIFY').thickness=.025
    return o
reset()
g=group('beef_cattle_visual_proxy')
ball('torso',g,(0,0,1.15),(.91,.42,.56),brown)
ball('rump',g,(-.67,0,1.12),(.42,.43,.48),brown)
ball('shoulder',g,(.58,0,1.19),(.4,.40,.48),brown)
neck=group('neck_pivot',g,(.57,0,1.31));ball('neck',neck,(.28,0,.03),(.49,.31,.35),brown)
head=group('head_pivot',neck,(.51,0,.03));ball('head',head,(.06,0,.05),(.35,.25,.30),brown);ball('muzzle',head,(.29,0,-.10),(.23,.23,.15),tan)
for s in [-1,1]:
    ball('eye_'+str(s),head,(.14,.216*s,.12),(.047,.031,.047),dark)
    ear=ball('ear_'+str(s),head,(-.12,.30*s,.18),(.18,.11,.056),brown);ear.rotation_euler[2]=s*.55
    box('RFID_tag_'+str(s),head,(-.12,.37*s,.10),(.12,.03,.12),yellow,.012)
    ball('nostril_'+str(s),head,(.45,.115*s,-.08),(.03,.04,.027),dark)
for x,name in [(-.60,'rear'),(.59,'front')]:
    for s,side in [(-1,'L'),(1,'R')]:
        pivot=group(f'{name}_{side}_hip',g,(x,s*.25,.93))
        ball('upper_leg',pivot,(0,0,-.24),(.15,.15,.31),brown)
        knee=group(f'{name}_{side}_knee',pivot,(0,0,-.48))
        ball('lower_leg',knee,(0,0,-.17),(.073,.073,.22),brown)
        box('hoof',knee,(.035,0,-.38),(.19,.16,.12),dark,.03)
tail=group('tail_pivot',g,(-.93,0,1.34));rod('tail',tail,(0,0,0),(-.21,0,-.52),.038,brown);ball('tail_tuft',tail,(-.22,0,-.54),(.09,.07,.12),dark)
save('horo-beef-cattle')
reset()
g=group('open_sided_livestock_barn_module')
box('foundation',g,(0,0,.1),(10,7,.2),concrete,.03)
for x in [-4.6,0,4.6]:
    for s in [-1,1]:
        box('column',g,(x,s*3.1,1.75),(.18,.18,3.3),steel)
    beam('truss_sloping_L',g,(x,-3.3,3.4),(x,0,4.5),.16,.16,steel)
    beam('truss_sloping_R',g,(x,0,4.5),(x,3.3,3.4),.16,.16,steel)
    beam('tie_beam',g,(x,-3.1,3.4),(x,3.1,3.4),.14,.14,steel)
roof=group('roof_removable',g)
for s in [-1,1]:
    box('roof_panel_'+str(s),roof,(0,s*1.72,4.0),(10.2,3.75,.10),cream,.02,(-s*.32,0,0))
for s in [-1,1]:
    for x in [-4.5,-2.25,0,2.25,4.5]:
        box('pen_post',g,(x,s*2.7,.67),(.09,.09,1.12),steel)
    for z in [.45,.9,1.15]:beam('pen_rail',g,(-4.5,s*2.7,z),(4.5,s*2.7,z),.065,.065,steel)
for s in [-1,1]:
    box('feed_trough_floor',g,(0,s*.65,.24),(9,.65,.16),concrete)
    for t in [-1,1]:box('feed_trough_wall',g,(0,s*.65+t*.32,.46),(9,.09,.38),concrete)
save('horo-open-sided-barn')
reset()
g=group('feed_hammer_mill_proxy')
for x in [-.8,.8]:
    for y in [-.45,.45]:box('leg',g,(x,y,.5),(.12,.12,1),steel)
box('mill_housing',g,(0,0,1.25),(1.8,1.08,1.1),green,.10)
hopper('inlet_hopper',g,(0,0,1.8),(1.3,1.1),(.48,.48),.75,steel)
rotor=group('rotor_pivot',g,(0,-.55,1.28))
cyl('shaft',rotor,(0,0,0),.09,1.3,steel,(0,1,0))
for i in range(8):
    a=2*pi*i/8;box('hammer_'+str(i),rotor,(.33*cos(a),0,.33*sin(a)),(.22,.6,.095),steel,.008,(0,-a,0))
cyl('removable_cover',g,(0,-.61,1.28),.48,.08,steel,(0,1,0),32)
cyl('drive_motor',g,(1.13,0,1.25),.25,.55,dark,(1,0,0))
hopper('outlet_chute',g,(0,0,.34),(.65,.65),(.32,.32),.39,steel)
save('horo-feed-hammer-mill')
reset()
g=group('horizontal_feed_mixer_proxy')
for x in [-1.25,1.25]:
    for y in [-.58,.58]:box('support_leg',g,(x,y,.5),(.14,.14,1),steel)
box('mixing_tub_base',g,(0,0,1.0),(3.1,1.45,.18),steel)
for s in [-1,1]:
    box('tub_longwall_'+str(s),g,(0,s*.74,1.52),(3.1,.10,1.0),green)
    box('tub_endwall_'+str(s),g,(s*1.55,0,1.52),(.1,1.45,1.0),steel)
rotor=group('paddle_shaft',g,(0,0,1.53))
cyl('shaft',rotor,(0,0,0),.10,3.3,steel,(1,0,0))
for i in range(10):
    x=-1.28+i*.285;a=i*pi/3
    rod('spoke',rotor,(x,0,0),(x,.53*cos(a),.53*sin(a)),.044,steel)
    box('mixing_paddle',rotor,(x,.54*cos(a),.54*sin(a)),(.24,.09,.29),steel,.012,(a,0,0))
cyl('motor',g,(-1.91,0,1.55),.28,.6,dark,(1,0,0))
lid=group('removable_lid',g,(0,0,2.05));box('lid',lid,(0,0,.05),(3.18,1.56,.10),green)
save('horo-feed-mixer')
reset()
g=group('automatic_feed_cart_proxy')
box('drive_frame',g,(0,0,.50),(2.8,1.48,.30),green)
for x in [-1,1]:
    for y in [-.8,.8]:
        w=group('wheel_pivot',g,(x,y,.35));cyl('tire',w,(0,0,0),.34,.24,rubber,(0,1,0));cyl('hub',w,(0,0,0),.17,.26,steel,(0,1,0))
hopper('feed_bin',g,(0,0,.67),(2.5,1.3),(1.4,.62),.93,steel)
box('feed_surface',g,(0,0,1.52),(2.23,1.1,.08),grain)
box('drive_cabinet',g,(-1.44,0,.89),(.48,1.24,.62),green)
auger=group('auger_pivot',g,(.75,0,.65));cyl('auger_shaft',auger,(0,0,0),.09,1.9,steel,(1,0,0))
for i in range(8):cyl('auger_flight_visual',auger,(-.83+i*.23,0,0),.23,.055,steel,(1,.55,0))
box('side_discharge_chute',g,(.65,.90,.63),(.56,.54,.15),steel,.025,(.24,0,0))
save('horo-auto-feed-cart')
reset()
g=group('industrial_meat_grinder_proxy')
for x in [-.63,.63]:
    for y in [-.38,.38]:box('leg',g,(x,y,.45),(.09,.09,.9),steel)
box('cabinet',g,(0,0,1.0),(1.48,.95,.6),steel)
hopper('loading_hopper',g,(-.21,0,1.30),(1.05,.82),(.45,.45),.60,steel)
cyl('grinder_tube',g,(.49,0,1.38),.25,.96,steel,(1,0,0))
rot=group('screw_pivot',g,(.49,0,1.38));cyl('shaft',rot,(0,0,0),.08,.82,steel,(1,0,0))
for i in range(7):cyl('flight_visual',rot,(-.34+i*.11,0,0),.21,.035,steel,(1,.35,0))
cyl('outlet_plate_removable',g,(1.02,0,1.38),.245,.075,steel,(1,0,0),32)
for i in range(12):
    a=i*2*pi/12;cyl('outlet_hole_visual',g,(1.063,.16*cos(a),1.38+.16*sin(a)),.024,.012,dark,(1,0,0),8)
box('control_panel',g,(-.41,-.49,1.08),(.38,.08,.23),dark)
save('horo-industrial-grinder')
reset()
g=group('tray_sealer_and_checkweigher_proxy')
for x in [-1.35,0,1.35]:
    for y in [-.41,.41]:box('leg',g,(x,y,.45),(.09,.09,.9),steel)
box('conveyor_frame',g,(0,0,.89),(3.4,.92,.16),steel)
box('conveyor_belt',g,(0,0,.995),(3.25,.74,.075),rubber)
for x in [-1.56,1.56]:
    roller=group('roller_pivot',g,(x,0,.97));cyl('roller',roller,(0,0,0),.11,.82,steel,(0,1,0))
for y in [-.48,.48]:box('sealer_column',g,(0,y,1.52),(.18,.15,1.12),steel)
box('sealing_head_housing',g,(0,0,1.98),(1.03,1.06,.40),cream)
press=group('press_head_pivot',g,(0,0,1.64));box('press_platen',press,(0,0,-.18),(.62,.67,.13),steel)
box('checkweigher_platform',g,(1.14,0,1.054),(.64,.74,.06),steel)
box('display',g,(1.15,-.59,1.51),(.36,.16,.32),dark)
for x in [-1.15,-.25,.93]:
    t=group('packed_meat_tray',g,(x,0,1.08));box('tray',t,(0,0,0),(.46,.29,.05),cream);box('meat_visual',t,(0,0,.068),(.38,.22,.07),red,.025)
save('horo-tray-sealer-checkweigher')
reset()
g=group('cold_room_module')
box('floor',g,(0,0,.08),(4,3.5,.16),concrete)
for s in [-1,1]:box('side_insulated_wall',g,(0,s*1.75,1.45),(4,.16,2.75),cream)
box('back_wall',g,(-2,0,1.45),(.16,3.5,2.75),cream)
box('removable_roof',g,(0,0,2.85),(4.18,3.65,.16),cream)
for s in [-1,1]:box('front_wall_section',g,(2,s*1.25,1.45),(.15,1,2.75),cream)
door=group('sliding_door_pivot',g,(2.11,0,0));box('insulated_door',door,(0,0,1.32),(.14,1.46,2.5),cream)
box('handle',door,(.15,-.48,1.25),(.1,.045,.30),steel)
box('door_track',g,(2.20,0,2.72),(.15,3.15,.08),steel)
box('evaporator',g,(-1.72,0,2.38),(.50,1.7,.38),steel)
for y in [-.52,.52]:cyl('fan_grille',g,(-1.43,y,2.38),.15,.05,dark,(1,0,0))
save('horo-industrial-cold-room')
reset()
g=group('reefer_trailer_visual_addon')
box('insulated_cargo_body',g,(0,0,1.39),(12,2.50,2.70),cream,.055)
for y in [-1.25,1.25]:
    box('side_lower_rail',g,(0,y,.10),(12,.08,.15),steel)
box('refrigeration_unit',g,(6.18,0,2.15),(.38,1.83,.92),cream,.07)
for i in range(10):box('reefer_vent',g,(6.39,-.72+i*.16,2.20),(.04,.09,.47),dark,.009)
for s in [-1,1]:
    d=group('rear_door_hinge_'+str(s),g,(-6.07,s*1.23,.1))
    box('rear_door',d,(0,-s*.60,1.27),(.10,1.20,2.54),cream)
    rod('locking_bar',d,(-.10,-s*.3,.16),(-.10,-s*.3,2.36),.033,steel)
save('horo-reefer-trailer-addon')
reset()
g=group('skewer_grill_and_tomatoes')
box('grill_body',g,(0,0,.75),(1.6,.65,.25),dark)
for x in [-.65,.65]:
    for y in [-.25,.25]:box('leg',g,(x,y,.36),(.055,.055,.72),steel)
for i in range(7):
    y=-.255+i*.085;sk=group('skewer_'+str(i),g,(0,y,.94))
    rod('skewer_rod',sk,(-.88,0,0),(.79,0,0),.012,steel)
    for j in range(5):box('kebab_piece',sk,(-.56+.25*j,0,.025),(.20,.072,.077),brown,.023)
for i in range(3):
    t=group('tomato_'+str(i),g,(1.10+.17*(i%2),-.15+.22*(i//2),.15));ball('tomato',t,(0,0,0),(.13,.13,.115),red)
    for j in range(5):
        a=j*2*pi/5;ball('leaf',t,(.045*cos(a),.045*sin(a),.102),(.052,.019,.013),leaf).rotation_euler[2]=a
save('horo-kebab-grill-tomatoes')
