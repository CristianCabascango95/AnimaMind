"""
AnimaMind - Tests Psicológicos en Español (base de datos local)
Tests interactivos, sin dependencias externas, 100% en español.
"""

TESTS_DB = [
    {
        "id": "gad7",
        "title": "Escala de Ansiedad Generalizada (GAD-7)",
        "category": "ansiedad",
        "category_label": "Ansiedad y Estrés",
        "category_icon": "😰",
        "description": "Evalúa la presencia y severidad de ansiedad generalizada en las últimas 2 semanas.",
        "questions_count": 7,
        "duration_min": 3,
        "difficulty": "Rápido",
        "instructions": "En las últimas 2 semanas, ¿con qué frecuencia le han molestado los siguientes problemas?",
        "options": ["Nunca", "Varios días", "Más de la mitad de los días", "Casi todos los días"],
        "option_values": [0, 1, 2, 3],
        "questions": [
            "Sentirse nervioso/a, ansioso/a o con los nervios de punta",
            "No poder dejar de preocuparse o no poder controlar la preocupación",
            "Preocuparse demasiado por diferentes cosas",
            "Dificultad para relajarse",
            "Estar tan inquieto/a que es difícil quedarse quieto/a",
            "Irritarse o enojarse fácilmente",
            "Tener miedo de que algo terrible pueda pasar"
        ],
        "scoring": [
            {"min": 0, "max": 4, "label": "Ansiedad mínima", "color": "#22c55e", "description": "Tus niveles de ansiedad están dentro de un rango normal. Continúa con tus hábitos de autocuidado.", "recommendation": "Mantén rutinas de relajación y bienestar como medida preventiva."},
            {"min": 5, "max": 9, "label": "Ansiedad leve", "color": "#84cc16", "description": "Presentas síntomas leves de ansiedad. Es importante prestarles atención antes de que escalen.", "recommendation": "Practica técnicas de respiración y mindfulness diariamente. Si persiste, consulta a un profesional."},
            {"min": 10, "max": 14, "label": "Ansiedad moderada", "color": "#f59e0b", "description": "Tus síntomas de ansiedad son moderados y pueden estar afectando tu calidad de vida.", "recommendation": "Se recomienda consultar con un psicólogo. La Terapia Cognitivo-Conductual es muy efectiva para este nivel."},
            {"min": 15, "max": 21, "label": "Ansiedad severa", "color": "#ef4444", "description": "Presentas síntomas severos de ansiedad que requieren atención profesional.", "recommendation": "Es importante buscar ayuda profesional pronto. No estás solo/a en esto."}
        ]
    },
    {
        "id": "phq9",
        "title": "Cuestionario de Salud del Paciente (PHQ-9)",
        "category": "depresion",
        "category_label": "Estado de Ánimo",
        "category_icon": "😔",
        "description": "Instrumento validado para detectar y medir la severidad de síntomas depresivos.",
        "questions_count": 9,
        "duration_min": 4,
        "difficulty": "Rápido",
        "instructions": "Durante las últimas 2 semanas, ¿con qué frecuencia le han molestado los siguientes problemas?",
        "options": ["Nunca", "Varios días", "Más de la mitad de los días", "Casi todos los días"],
        "option_values": [0, 1, 2, 3],
        "questions": [
            "Poco interés o placer en hacer las cosas",
            "Sentirse triste, deprimido/a o sin esperanza",
            "Problemas para dormir, mantenerse dormido/a o dormir demasiado",
            "Sentirse cansado/a o con poca energía",
            "Poco apetito o comer en exceso",
            "Sentirse mal consigo mismo/a, sentir que es un fracasado/a o que ha decepcionado a su familia",
            "Dificultad para concentrarse en cosas como leer el periódico o ver televisión",
            "Moverse o hablar tan despacio que otras personas lo han notado, o lo contrario: estar tan agitado/a que ha estado moviéndose mucho más de lo habitual",
            "Pensamientos de que estaría mejor muerto/a o de hacerse daño de alguna manera"
        ],
        "scoring": [
            {"min": 0, "max": 4, "label": "Sin depresión", "color": "#22c55e", "description": "No presentas síntomas significativos de depresión en este momento.", "recommendation": "Mantén buenos hábitos de sueño, ejercicio y conexión social."},
            {"min": 5, "max": 9, "label": "Depresión leve", "color": "#84cc16", "description": "Presentas algunos síntomas depresivos leves.", "recommendation": "Considera actividades de autocuidado y hablar con alguien de confianza. Monitorea cómo te sientes."},
            {"min": 10, "max": 14, "label": "Depresión moderada", "color": "#f59e0b", "description": "Tus síntomas son moderados y pueden impactar tu funcionamiento diario.", "recommendation": "Se recomienda buscar apoyo profesional. La terapia es muy efectiva a este nivel."},
            {"min": 15, "max": 19, "label": "Depresión moderada-severa", "color": "#f97316", "description": "Presentas síntomas depresivos importantes que requieren atención.", "recommendation": "Busca ayuda profesional pronto. Habla con tu médico o psicólogo."},
            {"min": 20, "max": 27, "label": "Depresión severa", "color": "#ef4444", "description": "Tus síntomas son severos y requieren atención profesional urgente.", "recommendation": "Por favor busca ayuda profesional de inmediato. No estás solo/a."}
        ]
    },
    {
        "id": "pss",
        "title": "Escala de Estrés Percibido (PSS-10)",
        "category": "estres",
        "category_label": "Estrés",
        "category_icon": "😤",
        "description": "Mide el grado en que las situaciones de tu vida se perciben como estresantes.",
        "questions_count": 10,
        "duration_min": 5,
        "difficulty": "Rápido",
        "instructions": "En el último mes, ¿con qué frecuencia has...?",
        "options": ["Nunca", "Casi nunca", "A veces", "Con bastante frecuencia", "Muy a menudo"],
        "option_values": [0, 1, 2, 3, 4],
        "reversed": [3, 4, 6, 7],
        "questions": [
            "¿Te has sentido afectado/a por algo que ocurrió inesperadamente?",
            "¿Te has sentido incapaz de controlar las cosas importantes de tu vida?",
            "¿Te has sentido nervioso/a o estresado/a?",
            "¿Has podido manejar con éxito los pequeños problemas irritantes de la vida?",
            "¿Has sentido que has afrontado eficazmente los cambios importantes que han ocurrido?",
            "¿Has confiado en tu capacidad para manejar tus problemas personales?",
            "¿Has sentido que las cosas te van bien?",
            "¿Has podido controlar las dificultades de tu vida?",
            "¿Te has sentido que tenías todo bajo control?",
            "¿Has sentido que las dificultades se acumulan tanto que no puedes superarlas?"
        ],
        "scoring": [
            {"min": 0, "max": 13, "label": "Estrés bajo", "color": "#22c55e", "description": "Tu nivel de estrés percibido es bajo.", "recommendation": "Continúa con tus estrategias de afrontamiento actuales."},
            {"min": 14, "max": 26, "label": "Estrés moderado", "color": "#f59e0b", "description": "Presentas un nivel moderado de estrés percibido.", "recommendation": "Considera incorporar técnicas de relajación y gestión del tiempo en tu rutina."},
            {"min": 27, "max": 40, "label": "Estrés alto", "color": "#ef4444", "description": "Tu nivel de estrés percibido es alto y puede afectar tu salud.", "recommendation": "Es recomendable buscar apoyo profesional y hacer cambios en tu estilo de vida."}
        ]
    },
    {
        "id": "rosenberg",
        "title": "Escala de Autoestima de Rosenberg",
        "category": "autoestima",
        "category_label": "Autoestima",
        "category_icon": "💪",
        "description": "Una de las escalas más utilizadas para evaluar la autoestima global. Desarrollada en 1965 y validada internacionalmente.",
        "questions_count": 10,
        "duration_min": 3,
        "difficulty": "Rápido",
        "instructions": "Indica tu grado de acuerdo o desacuerdo con cada afirmación.",
        "options": ["Muy en desacuerdo", "En desacuerdo", "De acuerdo", "Muy de acuerdo"],
        "option_values": [1, 2, 3, 4],
        "reversed": [1, 2, 4, 6, 7],
        "questions": [
            "Me siento una persona de valía, al menos en igual medida que los demás",
            "Creo que tengo varias cualidades buenas",
            "En general me inclino a pensar que soy un fracasado/a",
            "Soy capaz de hacer las cosas tan bien como la mayoría de las personas",
            "Creo que no tengo mucho de lo que estar orgulloso/a",
            "Tengo una actitud positiva hacia mí mismo/a",
            "En general me siento satisfecho/a de mí mismo/a",
            "Desearía tener más respeto por mí mismo/a",
            "Realmente me siento inútil en ciertas ocasiones",
            "Pienso que soy una persona que vale, por lo menos igual que los demás"
        ],
        "scoring": [
            {"min": 10, "max": 25, "label": "Autoestima baja", "color": "#ef4444", "description": "Tu autoestima actual es baja. Esto puede afectar tu bienestar y relaciones.", "recommendation": "La terapia cognitivo-conductual es muy efectiva para trabajar la autoestima. Considera buscar apoyo profesional."},
            {"min": 26, "max": 29, "label": "Autoestima media", "color": "#f59e0b", "description": "Tu autoestima está en un nivel medio con algunos aspectos a fortalecer.", "recommendation": "Trabaja en identificar y cuestionar tus pensamientos autocríticos."},
            {"min": 30, "max": 40, "label": "Autoestima alta", "color": "#22c55e", "description": "Tienes una autoestima saludable y positiva.", "recommendation": "Mantén tus prácticas de autocuidado y sigue cultivando una relación positiva contigo mismo/a."}
        ]
    },
    {
        "id": "tipi",
        "title": "Test de Personalidad Big Five (TIPI)",
        "category": "personalidad",
        "category_label": "Personalidad",
        "category_icon": "🧩",
        "description": "Versión breve del modelo de los 5 Grandes Factores de Personalidad: Extroversión, Amabilidad, Responsabilidad, Estabilidad Emocional y Apertura.",
        "questions_count": 10,
        "duration_min": 4,
        "difficulty": "Rápido",
        "instructions": "A continuación hay frases que pueden o no aplicarse a ti. Indica en qué medida estás de acuerdo o en desacuerdo con cada afirmación.",
        "options": ["Muy en desacuerdo", "En desacuerdo", "Algo en desacuerdo", "Ni acuerdo ni desacuerdo", "Algo de acuerdo", "De acuerdo", "Muy de acuerdo"],
        "option_values": [1, 2, 3, 4, 5, 6, 7],
        "dimensions": ["extraversion", "agreeableness", "conscientiousness", "stability", "openness"],
        "dimension_labels": ["Extroversión", "Amabilidad", "Responsabilidad", "Estabilidad Emocional", "Apertura a Experiencias"],
        "questions": [
            "Me veo como alguien extrovertido/a y entusiasta",
            "Me veo como alguien crítico/a y conflictivo/a",
            "Me veo como alguien organizado/a y autodisciplinado/a",
            "Me veo como alguien ansioso/a y que se perturba fácilmente",
            "Me veo como alguien abierto/a a nuevas experiencias y complejo/a",
            "Me veo como alguien reservado/a y callado/a",
            "Me veo como alguien simpático/a y considerado/a con los demás",
            "Me veo como alguien descuidado/a",
            "Me veo como alguien calmado/a y emocionalmente estable",
            "Me veo como alguien con pocos intereses artísticos o creativos"
        ],
        "scoring_type": "dimensions",
        "scoring": [
            {"min": 0, "max": 100, "label": "Perfil de Personalidad", "color": "#8b5cf6", "description": "Tu perfil de personalidad muestra tus tendencias en los 5 grandes factores.", "recommendation": "Conocer tu personalidad te ayuda a entender tus fortalezas y áreas de crecimiento."}
        ]
    },
    {
        "id": "asertividad",
        "title": "Test de Asertividad",
        "category": "habilidades",
        "category_label": "Habilidades Sociales",
        "category_icon": "💬",
        "description": "Evalúa tu capacidad de expresar tus pensamientos, sentimientos y necesidades de forma directa y respetuosa.",
        "questions_count": 12,
        "duration_min": 5,
        "difficulty": "Moderado",
        "instructions": "Indica con qué frecuencia actúas de la siguiente manera en situaciones cotidianas.",
        "options": ["Nunca o casi nunca", "A veces", "Frecuentemente", "Siempre o casi siempre"],
        "option_values": [0, 1, 2, 3],
        "questions": [
            "Expreso mis opiniones aunque sepas que pueden no gustar a los demás",
            "Defiendo mis derechos cuando alguien no los respeta",
            "Digo 'no' cuando no quiero hacer algo sin sentirme culpable",
            "Expreso directamente mis sentimientos tanto positivos como negativos",
            "Hago peticiones sin rodeos cuando necesito algo",
            "Inicio conversaciones con personas que no conozco",
            "Acepto críticas sin sentirme muy mal ni a la defensiva",
            "Cuando estoy en desacuerdo con alguien lo expreso claramente",
            "Pido disculpas cuando me equivoco sin exagerarlas",
            "Acepto cumplidos con naturalidad sin quitarles importancia",
            "Mantengo el contacto visual durante las conversaciones difíciles",
            "Exijo que me traten con respeto cuando siento que no es así"
        ],
        "scoring": [
            {"min": 0, "max": 15, "label": "Conducta no asertiva", "color": "#ef4444", "description": "Tiendes a una comunicación pasiva o agresiva.", "recommendation": "El entrenamiento en asertividad puede mejorar significativamente tus relaciones."},
            {"min": 16, "max": 25, "label": "Asertividad en desarrollo", "color": "#f59e0b", "description": "Tienes bases de asertividad pero hay áreas a desarrollar.", "recommendation": "Practica expresar tus necesidades en situaciones cotidianas de bajo riesgo."},
            {"min": 26, "max": 36, "label": "Alta asertividad", "color": "#22c55e", "description": "Tienes un nivel alto de asertividad en tu comunicación.", "recommendation": "Continúa cultivando estas habilidades y compártelas con quienes te rodean."}
        ]
    },
    {
        "id": "bienestar",
        "title": "Test de Bienestar Psicológico",
        "category": "bienestar",
        "category_label": "Bienestar General",
        "category_icon": "🌱",
        "description": "Evalúa tu nivel de bienestar psicológico en diferentes dimensiones: autonomía, propósito de vida, relaciones y crecimiento personal.",
        "questions_count": 12,
        "duration_min": 6,
        "difficulty": "Moderado",
        "instructions": "Indica tu grado de acuerdo con cada afirmación sobre tu vida actual.",
        "options": ["Totalmente en desacuerdo", "En desacuerdo", "Neutro", "De acuerdo", "Totalmente de acuerdo"],
        "option_values": [1, 2, 3, 4, 5],
        "questions": [
            "Soy capaz de tomar decisiones importantes sin depender de la aprobación de los demás",
            "Generalmente me siento bien con quien soy",
            "Mi vida tiene sentido y propósito claro",
            "Tengo relaciones cálidas y de confianza con otras personas",
            "Me siento en control de la mayoría de las situaciones de mi vida",
            "En general, siento que sigo creciendo como persona",
            "Me acepto con mis virtudes y mis defectos",
            "Soy optimista sobre mi futuro",
            "Me siento conectado/a con las personas que me importan",
            "Puedo gestionar bien mis responsabilidades diarias",
            "Me esfuerzo por seguir aprendiendo y desarrollándome",
            "Siento que contribuyo positivamente a la vida de otros"
        ],
        "scoring": [
            {"min": 12, "max": 35, "label": "Bienestar bajo", "color": "#ef4444", "description": "Tu bienestar psicológico actual está por debajo de lo ideal.", "recommendation": "Considera trabajar con un psicólogo para fortalecer estas áreas fundamentales."},
            {"min": 36, "max": 48, "label": "Bienestar moderado", "color": "#f59e0b", "description": "Tu bienestar tiene áreas fuertes y otras que puedes mejorar.", "recommendation": "Identifica qué áreas necesitan más atención e implementa pequeños cambios graduales."},
            {"min": 49, "max": 60, "label": "Bienestar alto", "color": "#22c55e", "description": "Tu bienestar psicológico es saludable y sólido.", "recommendation": "Comparte tus estrategias con otros y sigue cultivando tu crecimiento personal."}
        ]
    },
    {
        "id": "mindfulness",
        "title": "Escala de Mindfulness (MAAS adaptado)",
        "category": "mindfulness",
        "category_label": "Mindfulness",
        "category_icon": "🌿",
        "description": "Evalúa tu nivel de atención plena en el momento presente durante las actividades cotidianas.",
        "questions_count": 10,
        "duration_min": 4,
        "difficulty": "Rápido",
        "instructions": "Indica con qué frecuencia tienes las siguientes experiencias. Selecciona la respuesta más honesta.",
        "options": ["Casi siempre", "Con mucha frecuencia", "Algo frecuente", "Poco frecuente", "Casi nunca"],
        "option_values": [1, 2, 3, 4, 5],
        "questions": [
            "Podría estar experimentando alguna emoción sin ser consciente de ello hasta más tarde",
            "Rompo o derramo cosas por descuido, por no prestar atención o por estar pensando en otra cosa",
            "Me resulta difícil mantenerme concentrado en lo que está pasando en el momento presente",
            "Tiendo a caminar rápidamente para llegar a donde voy sin prestar atención a lo que experimento en el camino",
            "No consigo percibir si estoy tenso o tenso física y emocionalmente",
            "Olvido el nombre de alguien casi en el momento que me lo dicen",
            "Me parece que actúo en piloto automático sin ser muy consciente de lo que estoy haciendo",
            "Hago las tareas sin poner mucha atención en ellas",
            "Me encuentro escuchando a alguien con una oreja, haciendo otra cosa al mismo tiempo",
            "Conduzco, o camino a algún sitio, en modo piloto automático"
        ],
        "scoring": [
            {"min": 10, "max": 25, "label": "Bajo mindfulness", "color": "#ef4444", "description": "Tiendes a operar en modo automático con poca conciencia del presente.", "recommendation": "La práctica regular de meditación puede transformar significativamente tu calidad de vida."},
            {"min": 26, "max": 40, "label": "Mindfulness moderado", "color": "#f59e0b", "description": "Tienes cierta capacidad de atención plena que puedes desarrollar más.", "recommendation": "Prueba 10 minutos diarios de meditación guiada durante 30 días."},
            {"min": 41, "max": 50, "label": "Alto mindfulness", "color": "#22c55e", "description": "Tienes una buena capacidad de vivir el momento presente con conciencia.", "recommendation": "Sigue cultivando esta habilidad y considera profundizar en prácticas de meditación avanzada."}
        ]
    },
    {
        "id": "eqi",
        "title": "Test de Inteligencia Emocional",
        "category": "personalidad",
        "category_label": "Inteligencia Emocional",
        "category_icon": "❤️‍🔥",
        "description": "Evalúa tu capacidad para reconocer, comprender y gestionar tus propias emociones y las de los demás.",
        "questions_count": 8,
        "duration_min": 4,
        "difficulty": "Rápido",
        "instructions": "Lee cada afirmación y elige la opción que mejor describa cómo te comportas o sientes habitualmente.",
        "options": ["Nunca", "Rara vez", "A veces", "Casi siempre", "Siempre"],
        "option_values": [1, 2, 3, 4, 5],
        "questions": [
            "Puedo identificar fácilmente qué emoción estoy sintiendo en un momento dado",
            "Cuando estoy estresado/a o enojado/a, sé cómo calmarme rápidamente",
            "Me resulta fácil ponerme en el lugar de otras personas y entender su perspectiva",
            "Puedo hablar de mis sentimientos con personas cercanas sin sentir demasiada incomodidad",
            "Me doy cuenta de cuándo mi estado de ánimo está afectando mi comportamiento",
            "Suelo pensar antes de actuar o hablar cuando siento una emoción intensa",
            "Puedo notar cuando alguien cercano a mí está molesto, incluso si no lo dice",
            "Intento mantener una actitud positiva incluso frente a los problemas"
        ],
        "scoring": [
            {"min": 8, "max": 18, "label": "Inteligencia Emocional Baja", "color": "#ef4444", "description": "Puede resultarte difícil identificar y manejar emociones.", "recommendation": "Comienza a llevar un diario emocional para aprender a ponerle nombre a lo que sientes."},
            {"min": 19, "max": 30, "label": "Inteligencia Emocional Media", "color": "#f59e0b", "description": "Tienes habilidades emocionales básicas, pero hay momentos de desregulación.", "recommendation": "Practica la empatía activa y la pausa consciente antes de reaccionar impulsivamente."},
            {"min": 31, "max": 40, "label": "Inteligencia Emocional Alta", "color": "#22c55e", "description": "Posees un excelente manejo y comprensión emocional.", "recommendation": "Sigue utilizando tu inteligencia emocional para construir relaciones sólidas."}
        ]
    },
    {
        "id": "psqi_short",
        "title": "Test de Calidad del Sueño",
        "category": "bienestar",
        "category_label": "Hábitos y Salud",
        "category_icon": "🛌",
        "description": "Evalúa rápidamente la calidad de tu descanso y posibles problemas de sueño en el último mes.",
        "questions_count": 6,
        "duration_min": 3,
        "difficulty": "Muy Rápido",
        "instructions": "Durante el último mes, ¿con qué frecuencia has tenido los siguientes problemas?",
        "options": ["Nunca en el último mes", "Menos de una vez a la semana", "Una o dos veces a la semana", "Tres o más veces a la semana"],
        "option_values": [0, 1, 2, 3],
        "questions": [
            "No poder conciliar el sueño en la primera media hora",
            "Despertarse durante la noche o de madrugada",
            "Levantarse para ir al baño durante la noche",
            "Tener dificultades para respirar adecuadamente o toser/roncar",
            "Tener pesadillas o malos sueños",
            "Sentir somnolencia o falta de energía durante el día para hacer tus cosas"
        ],
        "scoring": [
            {"min": 0, "max": 4, "label": "Buena calidad de sueño", "color": "#22c55e", "description": "Tu descanso es reparador y adecuado.", "recommendation": "Mantén tus hábitos de higiene del sueño."},
            {"min": 5, "max": 10, "label": "Calidad de sueño regular", "color": "#f59e0b", "description": "Tu descanso está siendo interrumpido o es insuficiente.", "recommendation": "Intenta alejarte de pantallas 1 hora antes de dormir y mantén horarios fijos."},
            {"min": 11, "max": 18, "label": "Mala calidad de sueño", "color": "#ef4444", "description": "Presentas problemas significativos para dormir que afectan tu energía.", "recommendation": "Es recomendable consultar a un especialista en sueño o un médico."}
        ]
    },
    {
        "id": "dependencia",
        "title": "Cuestionario de Dependencia Emocional",
        "category": "habilidades",
        "category_label": "Relaciones",
        "category_icon": "🔗",
        "description": "Evalúa patrones de apego y dependencia en relaciones afectivas.",
        "questions_count": 8,
        "duration_min": 4,
        "difficulty": "Moderado",
        "instructions": "Responde con la mayor honestidad posible pensando en tus relaciones románticas pasadas o presentes.",
        "options": ["Totalmente falso", "Un poco verdadero", "Bastante verdadero", "Totalmente verdadero"],
        "option_values": [0, 1, 2, 3],
        "questions": [
            "Siento un miedo intenso a que mi pareja (o futura pareja) me abandone",
            "Necesito estar en contacto constante con mi pareja para sentirme tranquilo/a",
            "A menudo dejo de lado mis propios intereses o amistades por estar con mi pareja",
            "Siento que mi vida no tiene mucho sentido si no tengo una relación romántica",
            "Necesito que mi pareja me confirme constantemente que me quiere",
            "He aguantado situaciones de falta de respeto con tal de no terminar la relación",
            "Siento mucha ansiedad cuando mi pareja pasa tiempo con otras personas sin mí",
            "Me cuesta mucho tomar decisiones sin consultar a mi pareja"
        ],
        "scoring": [
            {"min": 0, "max": 6, "label": "Apego Seguro / Baja Dependencia", "color": "#22c55e", "description": "Mantienes tu individualidad dentro de tus relaciones.", "recommendation": "Sigue fomentando relaciones basadas en el respeto mutuo y la libertad."},
            {"min": 7, "max": 14, "label": "Dependencia Moderada", "color": "#f59e0b", "description": "Muestras algunos rasgos de apego ansioso.", "recommendation": "Es importante dedicar más tiempo a tus pasatiempos individuales y fortalecer tu autoestima independiente de la pareja."},
            {"min": 15, "max": 24, "label": "Alta Dependencia Emocional", "color": "#ef4444", "description": "Muestras fuertes señales de dependencia emocional y apego ansioso severo.", "recommendation": "La psicoterapia te será de gran ayuda para aprender a establecer límites saludables y recuperar tu autonomía afectiva."}
        ]
    }
]

def get_all_tests(category: str = None) -> dict:
    """Retorna todos los tests locales en español."""
    tests = TESTS_DB

    if category and category != 'all':
        tests = [t for t in tests if t['category'] == category]

    # Calcular categorías únicas con conteos
    cat_counts = {}
    for t in TESTS_DB:
        c = t['category']
        if c not in cat_counts:
            cat_counts[c] = {
                'key': c,
                'label': t['category_label'],
                'icon': t['category_icon'],
                'count': 0
            }
        cat_counts[c]['count'] += 1

    return {
        'total': len(TESTS_DB),
        'categories': list(cat_counts.values()),
        'tests': tests
    }


def get_test_by_id(test_id: str) -> dict | None:
    """Retorna un test completo por su ID."""
    for test in TESTS_DB:
        if test['id'] == test_id:
            return test
    return None
