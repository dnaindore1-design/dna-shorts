import bpy,sys,re,math,json
from mathutils import Vector
from svgpathtools import parse_path
MODE=sys.argv[1];OUT=sys.argv[2];W,H,S=map(int,sys.argv[3:6])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;C=bpy.data
def mat(n,col,metal=0,rough=.3,coat=0,trans=0,emit=0):
    m=C.materials.new(n);m.use_nodes=True;b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');I=b.inputs
    def s(k,v):
        if k in I:I[k].default_value=v
    s('Base Color',(*col,1));s('Metallic',metal);s('Roughness',rough);s('Coat Weight',coat);s('Coat Roughness',.06);s('Transmission Weight',trans)
    if emit:s('Emission Color',(*col,1));s('Emission Strength',emit)
    return m
gold=mat('gold',(1,.56,.10),1,.20);ivory=mat('iv',(1,.97,.88),0,.25,.8,0,.25);steel=mat('steel',(.82,.86,.92),1,.14);blue=mat('blue',(.004,.045,.30),0,.25,1);navy=mat('tube',(.01,.045,.16),0,.28,.8)
white=mat('white',(.9,.93,.97),0,.3,.6);red=mat('red',(.62,.004,.012),0,.22,1);teal=mat('teal',(.0,.24,.19),0,.22,1);black=mat('blk',(.01,.01,.012),0,.45)
def link(o,m,loc=(0,0,0),rot=(0,0,0)):
    if o.name not in sc.collection.objects:sc.collection.objects.link(o)
    o.data.materials.clear();o.data.materials.append(m);o.location=loc;o.rotation_euler=rot;return o
def poly(name,rings,ext,bev,m,loc,off=0):
    c=C.curves.new(name,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ext;c.bevel_depth=bev;c.bevel_resolution=5;c.offset=off
    for r in rings:
        s=c.splines.new('POLY');s.points.add(len(r)-1)
        for p,q in zip(s.points,r):p.co=(q[0],q[1],0,1)
        s.use_cyclic_u=True
    return link(C.objects.new(name,c),m,loc,(math.pi/2,0,0))
def tube(pts,r,m,name='t'):
    c=C.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=10;c.resolution_u=40;c.use_fill_caps=True
    s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    return link(C.objects.new(name,c),m)
def text(t,size,ext,bev,m,loc,rot=(math.pi/2,0,0)):
    c=C.curves.new(t,'FONT');c.body=t;c.size=size;c.extrude=ext;c.bevel_depth=bev;c.bevel_resolution=5;c.align_x='CENTER';c.align_y='CENTER';c.font=C.fonts.load('/usr/share/fonts/truetype/google-fonts/ofl/%s')if 0 else C.fonts.load(FONT);return link(C.objects.new(t,c),m,loc,rot)
FONT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'M900.ttf')
def prim(f,m,loc,rot=(0,0,0),bev=0,**k):
    f(location=loc,rotation=rot,**k);o=bpy.context.object;o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=6
    bpy.ops.object.shade_smooth() if not bev else None
    for p in o.data.polygons:p.use_smooth=True
    if bev:
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
# --- main slab
t=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'locs.json')))
if MODE in t:
    P=parse_path(t[MODE]);subs=sorted(P.continuous_subpaths(),key=lambda s:-abs(s.bbox()[1]-s.bbox()[0]))[:1]
    x0,x1,y0,y1=subs[0].bbox();k=6.3/max(x1-x0,(y1-y0)*1.25);rings=[]
    for s in subs:
        pts=[((g.start.real-(x0+x1)/2)*k,-(g.start.imag-(y0+y1)/2)*k) for g in s];q=[pts[0]]
        for p in pts[1:]:
            if math.dist(p,q[-1])>.055:q.append(p)
        rings.append(q)
    from shapely.geometry import Polygon
    G=Polygon(rings[0]).buffer(0);G=G.buffer(.07).buffer(-.13).buffer(.06)
    big=lambda g:max(g.geoms,key=lambda q:q.area) if g.geom_type=='MultiPolygon' else g
    R=lambda g:[list(big(g).simplify(.008).exterior.coords)[:-1]]
    poly('back',R(G.buffer(.13)),.24,.05,gold,(0,.28,0));poly('face',R(G.buffer(-.02)),.22,.06,blue,(0,-.10,0))
    nm=sys.argv[6];z=min(1.75,7.6/len(nm));text(nm,z,.10,.05,gold,(.16,-.50,.02));text(nm,z,.06,.012,ivory,(.16,-.70,.02))
else:
    for g,m,y,e,k in((2.55,gold,.28,.24,.97),(2.55,blue,-.10,.22,.90)):
        a=.95*k*(1.03 if m is gold else 1);L=g*k;poly('p',[[(-a,-L),(a,-L),(a,-a),(L,-a),(L,a),(a,a),(a,L),(-a,L),(-a,a),(-L,a),(-L,-a),(-a,-a)]],e,.1,m,(0,y,0))
# --- cross badge
def cross(c,s,m,y):
    a=.36*s;L=s;r=[(-a,-L),(a,-L),(a,-a),(L,-a),(L,a),(a,a),(a,L),(-a,L),(-a,a),(-L,a),(-L,-a),(-a,-a)];return poly('x',[r],.12*s,.09*s,m,(c[0],y,c[1]))
disc=prim(bpy.ops.mesh.primitive_cylinder_add,white,(-2.55,-.75,1.75),(math.pi/2,0,0),bev=.07,radius=.80,depth=.26,vertices=96)
cross((-2.55,1.75),.44,teal,-.98)
# --- stethoscope
y=-.95
tube([(2.45,y,-1.72),(1.55,y-.1,-2.55),(-.3,y,-2.75),(-2.3,y+.1,-2.45),(-3.75,y+.2,-1.2),(-3.95,y+.3,.5),(-3.72,y+.3,1.75)],.135,navy)
J=Vector((-3.72,y+.3,1.75))
for s,e in((-1,[(-4.25,2.7),(-4.35,3.5),(-3.98,4.05)]),(1,[(-3.2,2.7),(-3.05,3.5),(-3.42,4.05)])):
    a=[J+Vector((0,0,-.1)),Vector((J.x+s*.16,J.y,2.15)),Vector((e[0][0],J.y,e[0][1]))];tube(a,.115,navy)
    b=[Vector((e[0][0],J.y,e[0][1]-.05)),Vector((e[1][0],J.y,e[1][1])),Vector((e[2][0],J.y,e[2][1]))];tube(b,.065,steel)
    prim(bpy.ops.mesh.primitive_uv_sphere_add,black,(e[2][0],J.y,e[2][1]),radius=.15,segments=48,ring_count=24)
cp=(2.85,-1.35,-1.35);rx=math.pi/2-.12;rz=.28
for r,d,m,o in((.92,.20,steel,0),(.80,.24,black,-.03),(.70,.27,steel,-.05)):
    prim(bpy.ops.mesh.primitive_cylinder_add,m,(cp[0]+o*math.sin(-rz),cp[1]+o,cp[2]),(rx,0,rz),bev=.05,radius=r,depth=d,vertices=128)
prim(bpy.ops.mesh.primitive_cylinder_add,steel,(cp[0],cp[1]+.25,cp[2]),(rx,0,rz),bev=.05,radius=.42,depth=.45,vertices=96)
tube([(2.3,y,-1.85),(2.62,y+.02,-1.58)],.16,steel)
# --- capsules
def cap(loc,ang,m1,m2,r=.24):
    d=Vector((math.cos(ang),-.25,math.sin(ang))).normalized();L=.36;c=Vector(loc);q=d.to_track_quat('Z','Y').to_euler()
    for s,m in((1,m1),(-1,m2)):
        prim(bpy.ops.mesh.primitive_cylinder_add,m,c+d*s*L/2,q,radius=r*(1 if s>0 else .97),depth=L,vertices=64);prim(bpy.ops.mesh.primitive_uv_sphere_add,m,c+d*s*L,radius=r*(1 if s>0 else .97),segments=64,ring_count=32)
cap((3.35,-.9,1.95),.7,red,white);cap((2.55,-1.0,2.55),2.5,teal,white,.19)
# --- light: soft boxes reflect in metal
w=C.worlds.new('w');sc.world=w;w.use_nodes=True;next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(.10,.17,.33,1)
def area(loc,size,p,col=(1,1,1)):
    l=C.lights.new('a','AREA');l.energy=p;l.size=size;l.color=col;o=C.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-5,-8,7),5,1050,(1,.96,.9));area((7,-6,2),3.5,420,(.75,.87,1));area((0,-3,9),4,500);area((3,6,5),5,900,(1,.75,.4));area((-7,3,-2),4,500,(.3,.6,1));area((0,-10,-6),4,220)
cam=C.cameras.new('c');co=C.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.location=(1.7,-19,2.4);cam.lens=70;tg=Vector((-.3,0,.55));co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler()
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.device='CPU';r.film_transparent=True;r.resolution_x=W;r.resolution_y=H;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.filepath=OUT
bpy.ops.render.render(write_still=True)
