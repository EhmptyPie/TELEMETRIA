from django.db import models

class Marca(models.Model):
    nome = models.CharField(max_length=255)

class Veiculo(models.Model):
    marcaid = models.CharField(max_length=100)
    descricao = models.CharField(max_length=255)
    modeloid = models.CharField(max_length=100)
    ano = models.IntegerField()
    horimetro = models.IntegerField()

class Modelo(models.Model):
    nome = models.CharField(max_length=255)

class UnidadeMedida(models.Model):
    nome = models.CharField(max_length=255)

class Medicao(models.Model):
    Tipo = models.CharField(max_length=100)
    UnidadeMedidaId = models.ForeignKey(UnidadeMedida, on_delete=models.CASCADE)

class MedicaoVeiculo(models.Model):
    Veiculo = models.CharField(max_length=100)
    MedicaoId = models.ForeignKey(Medicao, on_delete=models.CASCADE)
    Data = models.DateTimeField()
    Valor = models.DecimalField(max_digits=10, decimal_places=2)

