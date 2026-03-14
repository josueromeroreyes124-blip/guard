# tables.py
import django_tables2 as tables
from .models import estadisticas

class estadisticas2(tables.Table):

    equipos = tables.Column(verbose_name="Equipos")
    jj = tables.Column(verbose_name="J-J ")
    jg = tables.Column(verbose_name="J-G ")
    jp = tables.Column(verbose_name="J-P")
    puntos = tables.Column(verbose_name="PUNTOS")
    gaf = tables.Column(verbose_name="G A F")
    gc = tables.Column(verbose_name="G EN C")
    dif = tables.Column(verbose_name="DIF")
    faltas = tables.Column(verbose_name="Faltas")

    acciones = tables.TemplateColumn(
        template_code="""
        <a href="{% url 'editar_estadistica' record.id %}">
            <button class='botonestabla'>Editar</button>
        </a>
        <a href="{% url 'eliminar_estadistica' record.id %}">
            <button class='botonestabla'>Eliminar</button>
        </a>
        """,
        verbose_name="Acciones",
        orderable=False
    )

    class Meta:
        model = estadisticas
        fields = (
            "equipos",
            "jj",
            "jg",
            "jp",
            "gaf",
            "gc",
            "dif",
            "faltas",
            "puntos",
            "acciones",
        )
        attrs = {"class": "mytable"}
        order_by = ("-puntos",)
