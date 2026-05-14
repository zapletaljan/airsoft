from django.db import models

class Arena(models.Model):
    nazev_areny = models.CharField(db_column='Nazev_areny', max_length=100)
    typ = models.CharField(max_length=20) 
    lokace = models.CharField(max_length=100)
    kapacita = models.IntegerField()
    email = models.CharField(max_length=100, blank=True, null=True)
    web = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.nazev_areny

class Hrac(models.Model):
    jmeno = models.CharField(max_length=100)
    oblibene_areny = models.ManyToManyField(Arena, related_name='oblibena_u_hracu', blank=True)

    class Meta:
        db_table = 'hraci'
        verbose_name = 'Hráč'
        verbose_name_plural = 'Hráči'

    def __str__(self):
        return self.jmeno

class Akce(models.Model):
    id = models.AutoField(primary_key=True)
    nazev_akce = models.CharField(db_column='Nazev_akce', max_length=100)
    datum_cas = models.DateTimeField(db_column='Datum_cas')
    id_arena = models.ForeignKey(Arena, on_delete=models.CASCADE, db_column='Id_arena')
    typ_hry = models.CharField(db_column='Typ_hry', max_length=50)
    cena_vstup = models.IntegerField(db_column='Cena_vstup', blank=True, null=True)
    pocet_prihlasenych = models.IntegerField(db_column='Pocet_prihlasenych', blank=True, null=True)

    class Meta:
        db_table = 'akce'
        verbose_name = 'Akce'
        verbose_name_plural = 'Akce'

    def __str__(self):
        return self.nazev_akce