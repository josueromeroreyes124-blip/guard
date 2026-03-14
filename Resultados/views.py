from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse
from .models import deporte, categoria, rama, equipo, estadisticas
import csv

# ======================
# INICIO
# ======================
def inicio(request):
    return render(request, 'inicio.html')

def calendario(request):
    return render(request, 'calendario.html')

def pago(request):
    return render(request, 'pago.html')

def inicio(request):
    return render(request, 'inicio.html')

def registros(request):
    return render(request, 'registros.html')

def convocatorias(request):
    return render(request, 'convocatorias.html')

def Tabla_admin(request):
    return render(request, 'Tabla_admin.html')

# ======================
# TABLA PRINCIPAL
# ======================
def tabla_inicio(request):
    deportes = deporte.objects.all()
    categorias = categoria.objects.all()
    ramas = rama.objects.all()

    equipos_qs = equipo.objects.all()

    # ======================
    # FILTROS
    # ======================
    deporte_id = request.GET.get('deporte')
    categoria_id = request.GET.get('categoria')
    rama_id = request.GET.get('rama')

    if deporte_id:
        equipos_qs = equipos_qs.filter(pertenenciadeporte__iddeporte=deporte_id)

    if categoria_id:
        equipos_qs = equipos_qs.filter(pertenenciacategoria_id=categoria_id)

    if rama_id:
        equipos_qs = equipos_qs.filter(pertenenciarama_id=rama_id)

    # ======================
    # ARMAR TABLA (EQUIPOS + ESTADÍSTICAS)
    # ======================
    tabla = []

    for eq in equipos_qs:
        est = estadisticas.objects.filter(equipos=eq).first()

        tabla.append({
            'equipo': eq.nombreequipo,
            'jj': est.jj if est else 0,
            'jg': est.jg if est else 0,
            'jp': est.jp if est else 0,
            'puntos': est.puntos if est else 0,
            'gaf': est.gaf if est else 0,
            'gc': est.gc if est else 0,
            'dif': est.dif if est else 0,
        })

        # ORDEN PROFESIONAL DE TABLA
    tabla = sorted(
        tabla,
        key=lambda x: (x['puntos'], x['dif'], x['jg']),
        reverse=True
)

# AGREGAR NÚMERO DE POSICIÓN
    for i, fila in enumerate(tabla, start=1):
        fila['posicion'] = i



    # ======================
    # EXPORTAR EXCEL
    # ======================
    if request.GET.get('exportar') == 'excel':
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="tabla_posiciones.csv"'

        writer = csv.writer(response)
        writer.writerow(['Equipo', 'JJ', 'JG', 'JP', 'Puntos', 'GF', 'GC', 'DIF'])

        for e in tabla:
            writer.writerow([
                e['equipo'],
                e['jj'],
                e['jg'],
                e['jp'],
                e['puntos'],
                e['gaf'],
                e['gc'],
                e['dif'],
            ])

        return response

    return render(request, 'tabla.html', {
        'deportes': deportes,
        'categorias': categorias,
        'ramas': ramas,
        'tabla': tabla,
    })

# ======================
# TABLA FILTRADA
# ======================
def table_view(request, categoria_id, rama_id):
    deportes = deporte.objects.all()
    categorias = categoria.objects.all()
    ramas = rama.objects.all()

    estadisticas_list = estadisticas.objects.filter(
        pertenenciacategoria_id=categoria_id,
        pertenenciarama_id=rama_id
    )

    return render(request, 'tabla.html', {
        'deportes': deportes,
        'categorias': categorias,
        'ramas': ramas,
        'estadisticas': estadisticas_list,
    })


# ======================
# CREAR ESTADISTICA (HTML SEPARADO)
# ======================
def crear_estadistica(request):
    equipos = equipo.objects.all()

    if request.method == 'POST':
        equipo_id = request.POST.get('equipo')
        jj = request.POST.get('jj')
        jg = request.POST.get('jg')
        jp = request.POST.get('jp')
        puntos = request.POST.get('puntos')
        gaf = request.POST.get('gaf')
        gc = request.POST.get('gc')
        faltas = request.POST.get('faltas')

        equipo_obj = get_object_or_404(equipo, id=equipo_id)

        estadisticas.objects.create(
            equipos=equipo_obj,
            jj=jj,
            jg=jg,
            jp=jp,
            puntos=puntos,
            gaf=gaf,
            gc=gc,
            dif=int(gaf) - int(gc),
            faltas=faltas,
            pertenenciarama=equipo_obj.pertenenciarama,
            pertenenciacategoria=equipo_obj.pertenenciacategoria,
            pertenenciadeporte=equipo_obj.pertenenciadeporte,
        )

        return redirect('TablaInicio')

    return render(request, 'crear_estadistica.html', {
        'equipos': equipos
    })


# ======================
# FILTROS AJAX
# ======================
def categorias_por_deporte(request, deporte_id):
    categorias = categoria.objects.filter(dep_id=deporte_id)
    data = [{'id': c.id, 'nombre': c.nombrecategoria} for c in categorias]
    return JsonResponse(data, safe=False)


def ramas_por_categoria(request, categoria_id):
    ramas = rama.objects.filter(pertenencia_id=categoria_id)
    data = [{'id': r.id, 'nombre': r.nombrerama} for r in ramas]
    return JsonResponse(data, safe=False)


# ======================
# CREAR RAMA (HTML SEPARADO TAMBIÉN)
# ======================
def crear_rama(request):
    categorias = categoria.objects.all()

    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        categoria_id = request.POST.get('categoria')

        categoria_obj = get_object_or_404(categoria, id=categoria_id)

        rama.objects.create(
            nombrerama=nombre,
            pertenencia=categoria_obj
        )

        return redirect('TablaInicio')

    return render(request, 'crear_rama.html', {
        'categorias': categorias
    })


# ======================
# EDITAR ESTADISTICA
# ======================
def editar_estadistica(request, id):
    est = get_object_or_404(estadisticas, id=id)

    if request.method == "POST":
        est.jj = int(request.POST.get("jj") or 0)
        est.jg = int(request.POST.get("jg") or 0)
        est.jp = int(request.POST.get("jp") or 0)
        est.puntos = int(request.POST.get("puntos") or 0)
        est.gaf = int(request.POST.get("gaf") or 0)
        est.gc = int(request.POST.get("gc") or 0)
        est.dif = int(request.POST.get("dif") or 0)
        est.faltas = int(request.POST.get("faltas") or 0)
        est.save()
        
        return redirect("TablaInicio")

    return render(request, "editar_estadistica.html", {
        "est": est
    })


# ======================
# ELIMINAR ESTADISTICA
# ======================
def eliminar_estadistica(request, id):
    est = get_object_or_404(estadisticas, id=id)
    est.delete()
    return redirect("TablaInicio")




#=====================================================================
#                   ADMIN
#======================================================================
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("panel_admin")
        else:
            return render(request, "auth/login.html", {
                "error": "Usuario o contraseña incorrectos"
            })

    return render(request, "auth/login.html")


@login_required
def panel_admin(request):
    return render(request, "admin/panel.html")


def logout_view(request):
    logout(request)
    return redirect("login")


from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render
from .models import deporte, categoria, rama, equipo, estadisticas

@login_required
@user_passes_test(lambda u: u.is_superuser)
def admin_tabla(request):
    deportes = deporte.objects.all()
    categorias = categoria.objects.all()
    ramas = rama.objects.all()

    equipos_qs = equipo.objects.all()

    # FILTROS
    deporte_id = request.GET.get('deporte')
    categoria_id = request.GET.get('categoria')
    rama_id = request.GET.get('rama')

    if deporte_id:
        equipos_qs = equipos_qs.filter(pertenenciadeporte_id=deporte_id)

    if categoria_id:
        equipos_qs = equipos_qs.filter(pertenenciacategoria_id=categoria_id)

    if rama_id:
        equipos_qs = equipos_qs.filter(pertenenciarama_id=rama_id)

    tabla = []

    for eq in equipos_qs:
        est = estadisticas.objects.filter(equipos=eq).first()

        tabla.append({
            'id': eq.id,
            'equipo': eq.nombreequipo,
            'jj': est.jj if est else 0,
            'jg': est.jg if est else 0,
            'jp': est.jp if est else 0,
            'gaf': est.gaf if est else 0,
            'gc': est.gc if est else 0,
            'dif': est.dif if est else 0,
            'puntos': est.puntos if est else 0,
        })
    
    # ORDEN PROFESIONAL
    tabla = sorted(
        tabla,
        key=lambda x: (x['puntos'], x['dif'], x['jg']),
        reverse=True
    )

    # POSICIÓN (usa otro nombre: fila)
    for i, fila in enumerate(tabla, start=1):
        fila['posicion'] = i


    return render(request, "admin/tabla_admin.html", {
        "deportes": deportes,
        "categorias": categorias,
        "ramas": ramas,
        "tabla": tabla
    })


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import equipo, estadisticas

@login_required
@user_passes_test(lambda u: u.is_superuser)
def editar_estadisticas(request, equipo_id):
    eq = get_object_or_404(equipo, id=equipo_id)

    est, created = estadisticas.objects.get_or_create(
        equipos=eq,
        defaults={
            'jj': 0,
            'jg': 0,
            'jp': 0,
            'puntos': 0,
            'gaf': 0,
            'gc': 0,
            'dif': 0,
            'faltas': 0,
            'pertenenciarama': eq.pertenenciarama,
            'pertenenciacategoria': eq.pertenenciacategoria,
            'pertenenciadeporte': eq.pertenenciadeporte,
        }
    )

    if request.method == "POST":
        est.jj = request.POST.get("jj")
        est.jg = request.POST.get("jg")
        est.jp = request.POST.get("jp")
        est.gaf = request.POST.get("gaf")
        est.gc = request.POST.get("gc")
        est.dif = request.POST.get("dif")
        est.puntos = request.POST.get("puntos")
        est.save()

        return redirect("admin_tabla")

    return render(request, "admin/editar_estadisticas.html", {
        "equipo": eq,
        "est": est
    })


@login_required
@user_passes_test(lambda u: u.is_superuser)
def eliminar_equipo(request, equipo_id):
    eq = get_object_or_404(equipo, id=equipo_id)

    if request.method == "POST":
        eq.delete()
        return redirect("admin_tabla")

    return render(request, "admin/eliminar_equipo.html", {
        "equipo": eq
    })



from django.contrib.auth.decorators import login_required, user_passes_test

@login_required
@user_passes_test(lambda u: u.is_superuser)
def crear_equipo(request):
    deportes = deporte.objects.all()
    categorias = categoria.objects.all()
    ramas = rama.objects.all()

    if request.method == "POST":
        nombre = request.POST.get("nombre")
        dep_id = request.POST.get("deporte")
        cat_id = request.POST.get("categoria")
        rama_id = request.POST.get("rama")

        dep = deporte.objects.get(iddeporte=dep_id)
        cat = categoria.objects.get(id=cat_id)
        ram = rama.objects.get(id=rama_id)

        eq = equipo.objects.create(
            nombreequipo=nombre,
            pertenenciadeporte=dep,
            pertenenciacategoria=cat,
            pertenenciarama=ram
        )

        estadisticas.objects.create(
            equipos=eq,
            jj=0, jg=0, jp=0,
            puntos=0, gaf=0, gc=0, dif=0,
            faltas=0,
            pertenenciadeporte=dep,
            pertenenciacategoria=cat,
            pertenenciarama=ram
        )

        return redirect("admin_tabla")

    return render(request, "admin/crear_equipo.html", {
        "deportes": deportes,
        "categorias": categorias,
        "ramas": ramas
    })


from django.contrib.auth.decorators import login_required, user_passes_test

@login_required
@user_passes_test(lambda u: u.is_superuser)
def admin_ramas(request):
    ramas = rama.objects.all()
    return render(request, "admin/ramas_admin.html", {
        "ramas": ramas
    })

@login_required
@user_passes_test(lambda u: u.is_superuser)
def crear_rama(request):
    categorias = categoria.objects.all()

    if request.method == "POST":
        nombre = request.POST.get("nombre")
        categoria_id = request.POST.get("categoria")

        cat = categoria.objects.get(id=categoria_id)

        rama.objects.create(
            nombrerama=nombre,
            pertenencia=cat
        )

        return redirect("admin_ramas")

    return render(request, "admin/crear_rama.html", {
        "categorias": categorias
    })


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import categoria, deporte

@login_required
@user_passes_test(lambda u: u.is_superuser)
def crear_categoria(request):
    deportes = deporte.objects.all()

    if request.method == "POST":
        nombre = request.POST.get("nombrecategoria")
        deporte_id = request.POST.get("deporte")

        # VALIDACIÓN SIMPLE
        if nombre and deporte_id:
            categoria.objects.create(
                nombrecategoria=nombre,
                dep_id=deporte_id
            )
            return redirect("admin_tabla")  # 🔥 vuelve a la tabla

    return render(request, "admin/crear_categoria.html", {
        "deportes": deportes
    })


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import equipo, deporte, categoria, rama

@login_required
@user_passes_test(lambda u: u.is_superuser)
def crear_equipo(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombreequipo')
        deporte_id = request.POST.get('deporte')
        categoria_id = request.POST.get('categoria')
        rama_id = request.POST.get('rama')

        equipo.objects.create(
            nombreequipo=nombre,
            pertenenciadeporte_id=deporte_id,
            pertenenciacategoria_id=categoria_id,
            pertenenciarama_id=rama_id
        )

        return redirect('admin_tabla')

    return render(request, 'admin/crear_equipo.html', {
        'deportes': deporte.objects.all(),
        'categorias': categoria.objects.all(),
        'ramas': rama.objects.all(),
    })

