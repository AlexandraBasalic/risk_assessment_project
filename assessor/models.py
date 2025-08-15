from django.db import models


class RiskCategory ( models.Model ) :
    name = models.CharField ( max_length=100 )
    description = models.TextField ( )

    class Meta :
        app_label = 'assessor'  # Explicit declaration

    def __str__ ( self ) :
        return self.name


class RiskAssessment(models.Model):
    title = models.CharField(max_length=200)
    category = models.ForeignKey (
        'RiskCategory' ,
        on_delete=models.CASCADE ,
        default=1  # Uses the category you just created
    )
    likelihood = models.PositiveIntegerField(
        choices=[(1, 'Low'), (2, 'Medium'), (3, 'High')],
        null=True,  # Temporary
        blank=True  # Temporary
    )
    impact = models.PositiveIntegerField(
        choices=[(1, 'Low'), (2, 'Medium'), (3, 'High')],
        null=True,  # Temporary
        blank=True  # Temporary
    )
    description = models.TextField(blank=True)

