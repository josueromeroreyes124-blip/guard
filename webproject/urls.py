from django.contrib import admin
from django.urls import path
from Resultados import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.inicio, name='Inicio'),

    path('tabla/', views.tabla_inicio, name='TablaInicio'),
    path('tabla/<int:categoria_id>/<int:rama_id>/', views.table_view, name='Tabla'),

    path('posiciones/crear/', views.crear_estadistica, name='crear_estadistica'),
    path('estadistica/editar/<int:id>/', views.editar_estadistica, name='editar_estadistica'),
    path('estadistica/eliminar/<int:id>/', views.eliminar_estadistica, name='eliminar_estadistica'),

    path('posiciones/categorias/<int:deporte_id>/', views.categorias_por_deporte),
    path('posiciones/ramas/<int:categoria_id>/', views.ramas_por_categoria),

    path('crear-rama/', views.crear_rama, name='crear_rama'),
    path('calendario/', views.calendario, name='calendario'),
    path('pago/', views.pago, name='pago'),
    path('registros/', views.registros, name='registros'),
    path('convocatorias/', views.convocatorias, name='convocatorias'),
    path('Tabla_admin/', views.Tabla_admin, name='Tabla_admin'),

    
    #====================================================
    #       ADMIN
    #====================================================
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("panel-admin/", views.panel_admin, name="panel_admin"),

    path("admin-tabla/", views.admin_tabla, name="admin_tabla"),

    path("panel-admin/equipos/", views.admin_tabla, name="admin_tabla"),

    path(
        "panel-admin/equipos/editar/<int:equipo_id>/",
        views.editar_estadisticas,
        name="editar_estadisticas"
    ),

    path(
        "panel-admin/equipos/eliminar/<int:equipo_id>/",
        views.eliminar_equipo,
        name="eliminar_equipo"
    ),

    path("admin-equipo/crear/", views.crear_equipo, name="crear_equipo"),


    path("admin-ramas/", views.admin_ramas, name="admin_ramas"),
    path("admin-ramas/crear/", views.crear_rama, name="crear_rama"),


    path("admin-categorias/crear/", views.crear_categoria, name="crear_categoria"),

    path("admin-equipos/crear/", views.crear_equipo, name="crear_equipo"),

]
