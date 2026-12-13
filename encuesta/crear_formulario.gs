// Crea la encuesta en Google Forms.
// Uso: pegar en https://script.google.com, elegir la función crearEncuesta y pulsar Ejecutar.
// Los enlaces aparecen en el registro de ejecución.

function crearEncuesta() {
  const form = FormApp.create('Encuesta: uso del celular y bienestar digital');
  form.setDescription(
    'Encuesta anónima para un proyecto universitario de Lógica de Programación. ' +
    'Toma unos 2 minutos. No se piden nombres ni correos.'
  );
  form.setCollectEmail(false);

  const frecuencia = ['Nunca', 'A veces', 'Casi siempre', 'Siempre'];

  opciones(form, '¿Qué edad tienes?', ['Menos de 18', '18-24', '25-34', '35 o más']);
  horas(form, '¿Cuántas horas crees que usaste el celular ayer?');
  form.addTextItem().setTitle('¿Qué app usaste más ayer?').setRequired(true);
  horas(form, '¿Cuántas horas crees que usaste esa app ayer?');
  opciones(form, '¿Para qué usas más el celular?',
    ['Redes sociales', 'Mensajes y llamadas', 'Videos o música', 'Juegos', 'Estudio', 'Trabajo']);
  opciones(form, '¿Con qué frecuencia el celular te quita sueño o tiempo de estudio o trabajo?', frecuencia);
  opciones(form, '¿Con qué frecuencia usas el celular en la cama antes de dormir?', frecuencia);
  opciones(form, '¿Con qué frecuencia revisas el celular sin haber recibido una notificación?', frecuencia);
  opciones(form, '¿Cómo consideras tu uso del celular?', ['Bajo', 'Adecuado', 'Excesivo']);
  horas(form, '¿Cuántas horas al día te parecería ideal usarlo?');
  opciones(form, '¿Has intentado reducir su uso?', ['No', 'Sí, y lo logré', 'Sí, pero no lo logré']);
  opciones(form, '¿Usarías un programa que analice tu uso y te dé recomendaciones?', ['Sí', 'Tal vez', 'No']);

  Logger.log('Enlace para compartir: ' + form.getPublishedUrl());
  Logger.log('Enlace para editar: ' + form.getEditUrl());
}

function opciones(form, titulo, valores) {
  form.addMultipleChoiceItem().setTitle(titulo).setChoiceValues(valores).setRequired(true);
}

function horas(form, titulo) {
  const validacion = FormApp.createTextValidation()
    .setHelpText('Escribe un número entre 0 y 24. Ejemplo: 5')
    .requireNumberBetween(0, 24)
    .build();
  form.addTextItem().setTitle(titulo).setHelpText('Solo el número de horas.')
    .setValidation(validacion).setRequired(true);
}
