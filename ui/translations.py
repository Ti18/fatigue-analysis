"""Centralized Russian and English interface copy."""

TEXT = {
    "en": {
        "title": "Fatigue Analysis",
        "intro": (
            "An educational project about sleep, school workload, entertainment screen time, "
            "study breaks, and daytime fatigue."
        ),
        "language": "Language",
        "questionnaire": "Questionnaire",
        "select_placeholder": "Choose an option",
        "unanswered_error": "Please answer all five questions before submitting.",
        "public_mode_notice": "Your history is stored only in this browser after you explicitly enable it. No shared response database is used.",
        "public_footer": "Do not enter names or identifying information. Browser history stays in the current browser profile and is not an account.",
        "history": "History",
        "sleep_question": "1. During the past 7 days, how long did you usually sleep on a school night?",
        "sleep_help": (
            "Think about school nights during the past 7 days. The 8–10 hour category is a project reference for ages 13–18, not a personal medical assessment."
        ),
        "sleep_options": {
            "under_7": "Less than 7 hours",
            "7_to_under_8": "At least 7, but less than 8 hours",
            "8_to_10": "8 to 10 hours",
            "over_10": "More than 10 hours",
        },
        "workload_question": "2. During the past 7 days, how demanding did your school workload feel?",
        "workload_help": "Rate how demanding your workload feels, not your grades or abilities.",
        "workload_scale": "1 - Very low · 2 - Low · 3 - Moderate · 4 - High · 5 - Very high",
        "screen_question": (
            "3. On a typical school day during the past 7 days, how much time did you spend on entertainment screens?"
        ),
        "screen_help": (
            "Count videos, games, and social media. Leave out screen time used for schoolwork. "
            "These ranges are project categories, not medical limits."
        ),
        "screen_options": {
            "under_2": "Less than 2 hours",
            "2_to_4": "2 to 4 hours",
            "over_4": "More than 4 hours",
        },
        "breaks_question": "4. During longer study sessions in the past 7 days, how often did you take a break?",
        "breaks_help": (
            "Think about most longer study sessions. Always = almost every session; often = more than half; sometimes = about half; rarely = less than half; never = no sessions. No fixed break length is assumed."
        ),
        "breaks_scale": "1 - Always · 2 - Often · 3 - Sometimes · 4 - Rarely · 5 - Never",
        "fatigue_question": "5. During the past 7 days, how often did you feel tired during the school day?",
        "fatigue_help": "Think about school days during the past 7 days, rather than one unusual day.",
        "fatigue_scale": "1 - Never · 2 - Rarely · 3 - Sometimes · 4 - Often · 5 - Very often",
        "analyze": "Analyze answers",
        "analysis_error": "We couldn't process these answers: {error}",
        "save_error": "The result was calculated, but it couldn't be saved: {error}",
        "save_success": "Your result has been saved on this device.",
        "result_heading": "Your result",
        "fatigue_score": "Fatigue-frequency score (0–4)",
        "fatigue_level": "How often you reported feeling tired",
        "fatigue_levels": {
            "lower": "Infrequent",
            "moderate": "Sometimes",
            "frequent": "Frequent",
        },
        "factor_scores": "Separate routine-factor scores",
        "possible_factors": "Possible factors to review",
        "no_factors": (
            "No factors were flagged by the project rules. This does not mean that no "
            "relationships exist."
        ),
        "recommendations": "Recommendations",
        "disclaimer": (
            "This is an educational summary of your answers, not a medical test or diagnosis. "
            "The factors shown are not proven causes of fatigue and do not replace advice from "
            "a health professional."
        ),
        "history_intro": "Entries saved on this device during the last 7 days.",
        "history_error": "We couldn't load the history: {error}",
        "no_history": "There are no entries from the last 7 days.",
        "date_time": "Date and time (UTC)",
        "history_fatigue": "Fatigue score",
        "data_source": "Entry type",
        "source_user": "Questionnaire",
        "chart_heading": "Fatigue scores over time",
        "chart_caption": "Scores range from 0 to 4 and come from the fatigue-frequency answer.",
        "delete_heading": "Delete an entry",
        "choose_entry": "Choose an entry",
        "delete_button": "Delete selected entry",
        "delete_success": "The entry was deleted.",
        "delete_missing": "That entry no longer exists.",
        "delete_error": "We couldn't delete the entry: {error}",
        "clear_heading": "Clear all history",
        "clear_warning": (
            "This deletes every saved entry from the local database. You can't undo this "
            "action."
        ),
        "confirm_clear": "I understand that all saved entries will be deleted.",
        "clear_button": "Clear all history",
        "clear_success_one": "Deleted 1 entry.",
        "clear_success_many": "Deleted {count} entries.",
        "clear_error": "We couldn't clear the history: {error}",
        "database_error": "We couldn't open the local database: {error}",
        "footer": (
            "Local storage is intended for one trusted personal device. Full entries are removed after 7 days and daily summaries after 30 days. Do not collect real student data until the school has approved the study and required consent is in place."
        ),
        "factor_labels": {
            "sleep": "Sleep duration",
            "workload": "School workload",
            "screen_time": "Entertainment screen time",
            "breaks": "Study breaks",
        },
        "recommendation_text": {
            "rec_sleep": (
                "Try to keep a regular sleep schedule and compare your sleep duration with the "
                "age-based reference range."
            ),
            "rec_workload": (
                "Break larger assignments into smaller steps. If your workload feels hard to "
                "manage, talk with a teacher or trusted adult about priorities."
            ),
            "rec_screen_time": (
                "When you review your routine, keep entertainment screen time separate from "
                "schoolwork. Screen time on its own does not show what causes fatigue."
            ),
            "rec_breaks": "Try taking short breaks during longer study sessions.",
            "rec_general_week": (
                "Notice how your routine and energy levels change over the week. Look for patterns "
                "rather than drawing conclusions from one day."
            ),
            "rec_general_change": (
                "Choose one small change to your routine that feels realistic to keep up for a "
                "week."
            ),
            "rec_general_support": (
                "If fatigue happens often, lasts a while, or gets in the way of daily life, talk "
                "with a trusted adult or a school health professional."
            ),
        },
    },
    "ru": {
        "title": "Анализ усталости",
        "intro": (
            "Учебный проект о сне, учебной нагрузке, времени за экраном в свободное время, "
            "перерывах и усталости в течение учебного дня."
        ),
        "language": "Язык",
        "questionnaire": "Анкета",
        "select_placeholder": "Выберите вариант",
        "unanswered_error": "Перед отправкой ответьте на все пять вопросов.",
        "public_mode_notice": "История сохраняется только в этом браузере после явного согласия. Общая база ответов не используется.",
        "public_footer": "Не вводите имена и другие идентифицирующие сведения. История остаётся в текущем профиле браузера и не является аккаунтом.",
        "history": "История",
        "sleep_question": "1. Сколько часов вы обычно спали в ночь перед учебным днём за последние 7 дней?",
        "sleep_help": "Вспомните учебные ночи за последние 7 дней. Диапазон 8–10 часов используется как ориентир проекта для возраста 13–18 лет, а не как индивидуальная медицинская оценка.",
        "sleep_options": {
            "under_7": "Меньше 7 часов",
            "7_to_under_8": "7 часов или больше, но меньше 8",
            "8_to_10": "От 8 до 10 часов",
            "over_10": "Больше 10 часов",
        },
        "workload_question": "2. Насколько высокой казалась вам учебная нагрузка за последние 7 дней?",
        "workload_help": (
            "Оцените, насколько высокой вам кажется нагрузка. Не ориентируйтесь на оценки или "
            "свои способности."
        ),
        "workload_scale": (
            "1 - Очень низкая · 2 - Низкая · 3 - Средняя · 4 - Высокая · 5 - Очень высокая"
        ),
        "screen_question": "3. Сколько времени в обычный учебный день за последние 7 дней вы проводили за экраном для развлечений?",
        "screen_help": (
            "Учитывайте видео, игры и соцсети. Время за экраном для учёбы не включайте. Эти "
            "категории выбраны для проекта и не являются медицинскими нормами."
        ),
        "screen_options": {
            "under_2": "Меньше 2 часов",
            "2_to_4": "От 2 до 4 часов",
            "over_4": "Больше 4 часов",
        },
        "breaks_question": "4. Как часто вы делали перерывы во время длительных занятий за последние 7 дней?",
        "breaks_help": "Вспомните большинство длительных занятий. Всегда — почти на каждом занятии; часто — более чем в половине; иногда — примерно в половине; редко — менее чем в половине; никогда — ни разу. Фиксированная длительность перерыва не предполагается.",
        "breaks_scale": "1 - Всегда · 2 - Часто · 3 - Иногда · 4 - Редко · 5 - Никогда",
        "fatigue_question": "5. Как часто вы чувствовали усталость в течение учебного дня за последние 7 дней?",
        "fatigue_help": "Вспомните учебные дни за последние 7 дней, а не один необычный день.",
        "fatigue_scale": "1 - Никогда · 2 - Редко · 3 - Иногда · 4 - Часто · 5 - Очень часто",
        "analyze": "Проанализировать ответы",
        "analysis_error": "Не удалось обработать ответы: {error}",
        "save_error": "Результат рассчитан, но сохранить его не удалось: {error}",
        "save_success": "Результат сохранён на этом устройстве.",
        "result_heading": "Ваш результат",
        "fatigue_score": "Балл по частоте ощущения усталости (0–4)",
        "fatigue_level": "Частота ощущения усталости",
        "fatigue_levels": {
            "lower": "Редко",
            "moderate": "Иногда",
            "frequent": "Часто",
        },
        "factor_scores": "Отдельные оценки привычек",
        "possible_factors": "На что стоит обратить внимание",
        "no_factors": (
            "По правилам проекта ни один фактор не получил ненулевой балл. Это не означает, что "
            "связи между показателями нет."
        ),
        "recommendations": "Рекомендации",
        "disclaimer": (
            "Это учебная сводка по вашим ответам, а не медицинское обследование и не диагноз. "
            "Указанные факторы не доказывают причину усталости и не заменяют консультацию "
            "специалиста."
        ),
        "history_intro": (
            "Здесь показаны записи, сохранённые на этом устройстве за последние 7 дней."
        ),
        "history_error": "Не удалось загрузить историю: {error}",
        "no_history": "За последние 7 дней записей нет.",
        "date_time": "Дата и время (UTC)",
        "history_fatigue": "Балл усталости",
        "data_source": "Тип записи",
        "source_user": "Ответы анкеты",
        "chart_heading": "Баллы усталости за последние дни",
        "chart_caption": (
            "Шкала от 0 до 4. Балл рассчитывается только по ответу о частоте усталости."
        ),
        "delete_heading": "Удалить запись",
        "choose_entry": "Выберите запись",
        "delete_button": "Удалить выбранную запись",
        "delete_success": "Запись удалена.",
        "delete_missing": "Этой записи уже нет в истории.",
        "delete_error": "Не удалось удалить запись: {error}",
        "clear_heading": "Очистить историю",
        "clear_warning": (
            "Будут удалены все записи из локальной базы. Отменить это действие нельзя."
        ),
        "confirm_clear": "Я понимаю, что все сохранённые записи будут удалены.",
        "clear_button": "Удалить всю историю",
        "clear_success_one": "Удалена 1 запись.",
        "clear_success_many": "Удалено записей: {count}.",
        "clear_error": "Не удалось очистить историю: {error}",
        "database_error": "Не удалось открыть локальную базу данных: {error}",
        "footer": (
            "Локальное хранение предназначено для одного доверенного личного устройства. Полные записи удаляются через 7 дней, дневные сводки — через 30 дней. Не собирайте реальные данные учащихся до одобрения исследования школой и получения необходимых согласий."
        ),
        "factor_labels": {
            "sleep": "Продолжительность сна",
            "workload": "Учебная нагрузка",
            "screen_time": "Экранное время для развлечений",
            "breaks": "Перерывы во время учёбы",
        },
        "recommendation_text": {
            "rec_sleep": (
                "Старайтесь ложиться спать и вставать примерно в одно и то же время. Сравните "
                "продолжительность своего сна с возрастным ориентиром."
            ),
            "rec_workload": (
                "Разделите большие задания на небольшие шаги. Если дел слишком много, обсудите с "
                "учителем или взрослым, которому доверяете, что важно сделать в первую очередь."
            ),
            "rec_screen_time": (
                "Оценивая свой распорядок, отдельно учитывайте время на развлечения и время за "
                "экраном для учёбы. По одному лишь экранному времени нельзя понять, из-за чего "
                "возникает усталость."
            ),
            "rec_breaks": "Во время долгих занятий делайте короткие перерывы.",
            "rec_general_week": (
                "В течение недели обращайте внимание на свой распорядок и самочувствие. Ищите "
                "закономерности, а не делайте вывод по одному дню."
            ),
            "rec_general_change": (
                "Попробуйте изменить что-то одно в распорядке. Выберите небольшой шаг, которого "
                "реально придерживаться всю неделю."
            ),
            "rec_general_support": (
                "Если вы часто чувствуете усталость, она долго не проходит или мешает обычным "
                "делам, поговорите со взрослым, которому доверяете, или со школьным медработником."
            ),
        },
    },
}


# Additional interface copy for the Calm Wellness redesign.
TEXT["en"].update({
    "eyebrow": "STUDENT WELLBEING PROJECT",
    "lead": "A simple way to reflect on sleep, study habits, and how often you feel tired during the school day.",
    "questionnaire_subtitle": "Answer five short questions about a typical school day. There are no right or wrong answers.",
    "questionnaire_integrity_note": "Answer based on your experience during the past 7 days. The questionnaire is for reflection, not diagnosis.",
    "progress_title": "Your progress",
    "progress_label": "{count} of 5 questions answered",
    "workload_values": {1: "1 · Very low", 2: "2 · Low", 3: "3 · Moderate", 4: "4 · High", 5: "5 · Very high"},
    "breaks_values": {1: "1 · Always", 2: "2 · Often", 3: "3 · Sometimes", 4: "4 · Rarely", 5: "5 · Never"},
    "fatigue_values": {1: "1 · Never", 2: "2 · Rarely", 3: "3 · Sometimes", 4: "4 · Often", 5: "5 · Very often"},
    "result_intro": "A summary based on the answers you selected. It is a reflection tool, not a diagnosis.",
    "score_context": "This score reflects how often you reported feeling tired. It is not a medical measurement.",
    "recommendation_item": "Recommendation {number}",
    "method_heading": "How the result is calculated",
    "method_intro": "The project uses a simple set of rules to summarize the questionnaire. It does not estimate medical risk.",
    "method_total": "The overall fatigue score is calculated only from the fifth answer: the selected frequency is converted to a score from 0 to 4.",
    "method_factors": "Sleep, perceived workload, entertainment screen time, and study breaks each receive a separate factor score from 0 to 2. Up to two non-zero factors with the highest scores are shown.",
    "method_limits": "These scores describe the answers; they do not prove that a factor causes fatigue. The categories are project rules, not a clinically validated assessment.",
    "stats_heading": "Your local statistics",
    "stats_caption": "Only entries saved on this device during the last 7 days are included.",
    "stats_submissions": "Entries",
    "stats_average": "Mean score across entries",
    "stats_frequent": "Frequent-fatigue entries",
    "stats_distribution": "Category distribution",
    "stats_entries_chart": "Individual entries over time",
    "result_outdated": "Your answers have changed since this result was calculated. Analyze them again to update the result.",
    "download_csv": "Download this result as CSV",
    "csv_exported_at": "Exported at (UTC)",
    "csv_field": "Field",
    "csv_value": "Value",
    "csv_sleep": "Sleep duration",
    "csv_workload": "Perceived school workload",
    "csv_screen": "Entertainment screen time",
    "csv_breaks": "Study breaks",
    "csv_frequency": "Fatigue frequency answer",
    "csv_score": "Fatigue score (0-4)",
    "csv_level": "Fatigue frequency category",
    "csv_factor_sleep": "Sleep factor score (0-2)",
    "csv_factor_workload": "Workload factor score (0-2)",
    "csv_factor_screen": "Screen-time factor score (0-2)",
    "csv_factor_breaks": "Breaks factor score (0-2)",
    "csv_possible_factors": "Possible factors to review",
    "csv_recommendations": "Recommendations",
})

TEXT["ru"].update({
    "eyebrow": "УЧЕБНЫЙ ПРОЕКТ О САМОЧУВСТВИИ",
    "lead": "Простой способ обратить внимание на сон, учебные привычки и частоту ощущения усталости в течение учебного дня.",
    "questionnaire_subtitle": "Ответьте на пять коротких вопросов об обычном учебном дне. Здесь нет правильных или неправильных ответов.",
    "questionnaire_integrity_note": "Отвечайте, опираясь на свой опыт за последние 7 дней. Анкета предназначена для самоанализа, а не для диагностики.",
    "progress_title": "Ваш прогресс",
    "progress_label": "Отвечено вопросов: {count} из 5",
    "workload_values": {1: "1 · Очень низкая", 2: "2 · Низкая", 3: "3 · Средняя", 4: "4 · Высокая", 5: "5 · Очень высокая"},
    "breaks_values": {1: "1 · Всегда", 2: "2 · Часто", 3: "3 · Иногда", 4: "4 · Редко", 5: "5 · Никогда"},
    "fatigue_values": {1: "1 · Никогда", 2: "2 · Редко", 3: "3 · Иногда", 4: "4 · Часто", 5: "5 · Очень часто"},
    "result_intro": "Сводка по выбранным ответам. Это инструмент для самооценки, а не диагностика.",
    "score_context": "Этот балл отражает, как часто вы сообщали об ощущении усталости. Это не медицинское измерение.",
    "recommendation_item": "Рекомендация {number}",
    "method_heading": "Как рассчитывается результат",
    "method_intro": "Проект использует простой набор правил для обработки анкеты. Он не оценивает медицинские риски.",
    "method_total": "Общий балл усталости рассчитывается только по пятому ответу: выбранная частота переводится в балл от 0 до 4.",
    "method_factors": "Сон, субъективная учебная нагрузка, экранное время для развлечений и перерывы получают отдельные оценки от 0 до 2. Отображаются до двух ненулевых факторов с наибольшими оценками.",
    "method_limits": "Эти оценки описывают ответы, но не доказывают, что какой-либо фактор вызывает усталость. Категории являются правилами проекта, а не клинически подтверждённой методикой.",
    "stats_heading": "Ваша локальная статистика",
    "stats_caption": "Учитываются только записи, сохранённые на этом устройстве за последние 7 дней.",
    "stats_submissions": "Записей",
    "stats_average": "Средний балл по записям",
    "stats_frequent": "Записей с частым ощущением усталости",
    "stats_distribution": "Распределение по категориям",
    "stats_entries_chart": "Отдельные записи во времени",
    "result_outdated": "Ответы изменились после расчёта этого результата. Проанализируйте их ещё раз, чтобы обновить результат.",
    "download_csv": "Скачать результат в CSV",
    "csv_exported_at": "Дата экспорта (UTC)",
    "csv_field": "Поле",
    "csv_value": "Значение",
    "csv_sleep": "Продолжительность сна",
    "csv_workload": "Субъективная учебная нагрузка",
    "csv_screen": "Экранное время для развлечений",
    "csv_breaks": "Перерывы во время учёбы",
    "csv_frequency": "Ответ о частоте усталости",
    "csv_score": "Балл усталости (0–4)",
    "csv_level": "Категория частоты усталости",
    "csv_factor_sleep": "Оценка фактора сна (0–2)",
    "csv_factor_workload": "Оценка фактора нагрузки (0–2)",
    "csv_factor_screen": "Оценка фактора экранного времени (0–2)",
    "csv_factor_breaks": "Оценка фактора перерывов (0–2)",
    "csv_possible_factors": "Факторы, на которые стоит обратить внимание",
    "csv_recommendations": "Рекомендации",
})


# Localized copy for privacy, retention, history, methodology, next steps and exports.
TEXT["en"].update({
    "browser_history_notice": "History is stored in this browser only after you enable it in Overview or History. Detailed answers stay for up to 7 days and daily summaries for up to 30 days. They are not written to the app's shared database.",
    "browser_saved_success": "Saved in this browser. Your history is available the next time you visit from this browser profile.",
    "browser_saving_pending": "Saving this entry in your browser…",
    "storage_consent": "I agree to save my answers on this device",
    "storage_consent_help": "Full questionnaire entries are kept in this browser profile for up to 7 days. Daily summaries are kept for up to 30 days and may still reveal a single entry when only one was submitted that day. Enabling history saves the current unsaved check-in (if any) once in this browser profile and saves future eligible check-ins; questionnaire answers are still sent to the Streamlit app process for scoring. This is local storage, not an account; anyone with access to this browser profile may view it. Turning off saving stops future saves but does not delete existing data; use Clear history to remove it.",
    "storage_opt_in_notice": "Local storage is available only after explicit consent. If you enable it, the current unsaved check-in (if any) is saved once in this browser profile, and future eligible check-ins are saved too. The questionnaire result is calculated by the Streamlit app process, not only in this browser. Without consent, your result is shown in this session and is not saved.",
    "storage_off_notice": "Browser history is off. Your result remains available in this session but will not be added to history.",
    "storage_existing_history_notice": "Saving is off, but previous history in this browser is still available to review or delete. No new entries will be saved until you enable it again.",
    "storage_enabled_notice": "Before submitting: if browser history is enabled, your full entry will be stored in this browser profile for up to 7 days. A daily summary is retained for up to 30 days.",
    "consent_required": "To save an entry, choose Enable browser history in the Overview or History tab. You can still use the questionnaire without saving.",
    "saved_local_success": "Your entry was saved in this browser. Full answers are retained for up to 7 days; daily summaries for up to 30 days.",
    "not_saved_success": "Your result is ready. It has not been saved.",
    "about_heading": "About this tool",
    "about_text": "Fatigue Analysis is an educational school project created by a team of three students. It helps users reflect on self-reported routines and how often they feel tired during the school day. It is not a medical product.",
    "app_version": "Version {version} · Product & UX Evolution candidate",
    "research_question": "Research question",
    "research_question_text": "How are self-reported sleep duration, perceived school workload, entertainment screen time, and study-break frequency associated with self-reported daytime fatigue among secondary-school students?",
    "research_plan_download": "Download the research outline",
    "method_table_heading": "How answers are converted into factor scores",
    "method_factor": "Factor",
    "method_answer": "Answer",
    "method_points": "Points",
    "sleep_over_10_note": "The current project rule assigns 1 point to the more-than-10-hours category. This is a design choice in the current scoring table; its rationale has not been clinically validated and should be reviewed with the project supervisor.",
    "method_no_causation": "Factor scores are labels applied to individual answers. They do not measure a relationship with fatigue and do not identify a cause.",
    "factor_answer": "Your answer",
    "factor_rule": "Scoring rule",
    "factor_meaning": "What this score means",
    "factor_explanation": "This score is the point value assigned to the answer you selected in the project's rule table. It describes that answer only; it does not show that the factor caused fatigue.",
    "next_step_heading": "My next small step",
    "next_step_intro": "Choose one practical idea that feels realistic for you. This is optional; there is no score or penalty for not trying it.",
    "next_step_choose": "Choose a next step",
    "next_step_save": "Confirm this next step",
    "next_step_confirmed": "YOUR CONFIRMED NEXT STEP",
    "next_step_tried": "I tried this",
    "next_step_saved": "This choice is attached to this check-in when browser history is enabled. Otherwise, it stays in the current session.",
    "about_kicker": "PROJECT OVERVIEW",
    "about_scope_note": "The tool is educational and does not diagnose fatigue or identify medical causes.",
    "about_method_title": "How the check-in works",
    "about_method_text": "Five questionnaire answers are used to calculate the project score and separate routine-factor scores. Three practical suggestions are selected from the recommendation library. Optional reflection prompts do not affect the score.",
    "next_step_marked": "Marked as tried for this session. This is a personal note, not a performance score.",
    "next_step_not_marked": "Not marked as tried",
    "recommendation_titles": {
        "rec_sleep": "Make your routine easier to repeat",
        "rec_workload": "Make the workload more manageable",
        "rec_screen_time": "Notice how you use entertainment screens",
        "rec_breaks": "Plan a natural pause during longer study sessions",
        "rec_general_week": "Look for patterns across the week",
        "rec_general_change": "Choose one small change",
        "rec_general_support": "Talk with someone you trust if fatigue persists",
    },
    "recommendation_text": {
        "rec_sleep": "Look at the times you usually go to bed and wake up on school nights. If the schedule changes a lot, consider one small part of the evening or morning routine that feels realistic to keep more consistent. The sleep category in this project only reflects the range you selected. It does not explain why you feel tired or prescribe a personal sleep target. The 8–10 hour reference is a project reference for ages 13–18, not an individual medical assessment.",
        "rec_workload": "Write down the assignments or study tasks that are on your mind, then divide one large task into smaller steps. Choose a first step that can be started without solving the whole assignment at once. If several deadlines compete, consider asking a teacher or trusted adult to help clarify priorities. The app records your own rating of workload; it does not assess your ability or the objective difficulty of your studies.",
        "rec_screen_time": "For a few typical school days, notice how you divide entertainment screen time between videos, games, and social media. Keep that separate from screen use for lessons or homework, as the questionnaire asks about entertainment only. If you decide to change something, choose a small and realistic adjustment rather than treating the category as a rule. The app's screen-time groups are project categories, not health limits, and they do not prove a cause of fatigue.",
        "rec_breaks": "Think about where a natural pause could fit into a longer study session, such as after finishing one exercise or a section of reading. During a pause, you might stand up, get some water, or briefly look away from the task. There is no single break schedule prescribed by this project. The score only reflects how often you reported taking breaks; it does not show that breaks explain your fatigue.",
        "rec_general_week": "For several school days, notice how your schedule and your own sense of energy vary. You could make a brief note after school about what your day was like, without recording names or private details. Compare more than one day before deciding that a pattern exists. A few self-reported entries can help you reflect, but they are not enough to establish a scientific relationship or a cause.",
        "rec_general_change": "Pick one small adjustment that you can realistically try for a few days, such as preparing a short task list or choosing a natural pause during study. Keep the change specific and easy to remember. You do not need to change several habits at once, and there is no need to judge yourself if the plan does not fit every day. The purpose is reflection, not a target or competition.",
        "rec_general_support": "If feeling tired happens often, continues over time, or makes school or everyday activities difficult, consider talking with a trusted adult, a parent or guardian, or a school health professional. You can describe what you have noticed in your routine and how you have been feeling. This app cannot determine a medical reason for fatigue, so a conversation with a qualified person is more appropriate than relying on an app score.",
    },
    "history_heading": "Your history and trends",
    "history_caption": "Detailed answers are kept for up to 7 days. Daily summaries are kept for up to 30 days on this device, if you consented to local storage.",
    "period_filter": "Period to display",
    "last_7_days": "Last 7 days",
    "last_30_days": "Last 30 days",
    "summary_entries": "Saved entries in period",
    "summary_mean_fatigue": "Average fatigue-frequency score",
    "summary_frequent": "Frequent category entries",
    "trend_fatigue": "Daily average fatigue-frequency score",
    "trend_factors": "Daily average factor scores",
    "stats_distribution_alt": "Counts of saved entries in each fatigue-frequency category for the selected period.",
    "trend_fatigue_alt": "Average fatigue-frequency score for each day with saved entries in the selected period.",
    "trend_factors_alt": "Daily average scores for sleep, workload, entertainment screen time, and study breaks.",
    "trend_insufficient": "More daily entries are needed before a trend chart is useful. Individual entries are shown below when available.",
    "no_history_title": "No saved history yet",
    "no_history_body": "After you opt in to local storage and complete the questionnaire, your recent entries and daily summaries will appear here.",
    "last_result": "Latest saved entry on this device",
    "previous_result": "Previous saved entry",
    "change_up": "The daily average increased by {amount} points compared with the previous available day. This describes recorded answers only.",
    "change_down": "The daily average decreased by {amount} points compared with the previous available day. This describes recorded answers only.",
    "change_same": "The daily average is the same as on the previous available day.",
    "no_previous": "One saved entry is not enough to compare changes.",
    "date_time": "Date and time",
    "delete_heading": "Delete a recent detailed entry",
    "delete_button": "Delete selected entry",
    "clear_heading": "Clear all local history and summaries",
    "clear_warning": "This removes all detailed entries and daily summaries from this device. This cannot be undone.",
    "storage_policy_short": "Detailed answers: 7 days · Daily summaries: 30 days",
    "edit_answers": "Edit my answers",
    "reset_answers": "Reset all answers",
    "answers_reset": "Answers have been reset. You can start again.",
    "about_faq": "About and frequently asked questions",
    "faq_storage_q": "Where are my answers stored?",
    "faq_storage_a": "Your check-ins are stored in IndexedDB in the current browser profile. Detailed answers are retained for up to 7 days and daily summaries for up to 30 days. They are not stored in the app's shared database and do not sync across devices. Anyone with access to this same browser profile may view the history. Clearing browser data may remove it.",
    "faq_method_q": "Does the result identify the cause of fatigue?",
    "faq_method_a": "No. The overall score comes only from the frequency answer. Other factor scores are separate rules applied to individual answers; they do not establish an association or cause.",
    "faq_scope_q": "Is this a medical test?",
    "faq_scope_a": "No. This is an educational self-reflection tool, not a medical test, diagnosis, or treatment recommendation.",
    "faq_team_q": "Who developed the project?",
    "faq_team_a": "The application was developed by a team of three students as a school project. Specific roles are described in the team's project documentation.",
    "pdf_download": "Download this result as PDF",
    "pdf_unavailable": "PDF export is unavailable because a Unicode font could not be found. CSV export is still available.",
    "pdf_error": "The PDF could not be created: {error}",
    "theme_setting": "Theme",
    "theme_light": "Light",
    "theme_dark": "Dark",
    "text_setting": "Text size",
    "text_standard": "Standard",
    "text_large": "Large",
    "density_setting": "Layout density",
    "density_balanced": "Balanced",
    "density_compact": "Compact",
    "research_plan_note": "Researcher-only statistics and group-data export are not enabled. They require school approval, approved consent procedures, and an authorised dataset.",
    "returning_title": "Welcome back",
    "returning_last": "Your latest saved entry on this device was {date}. Its fatigue-frequency score was {score}/4.",
    "consent_required": "To save an entry, choose Enable browser history in the Overview or History tab. You can still use the questionnaire without saving.",
})

TEXT["ru"].update({
    "browser_history_notice": "Историю можно включить во вкладке «Обзор» или «История». Только после согласия записи будут храниться в этом браузере: подробные ответы до 7 дней, дневные сводки до 30 дней. Они не записываются в общую базу приложения.",
    "browser_saved_success": "Сохранено в этом браузере. История будет доступна при следующем посещении из этого профиля браузера.",
    "browser_saving_pending": "Сохраняем запись в браузере…",
    "storage_consent": "Я согласен/согласна сохранять ответы на этом устройстве",
    "storage_consent_help": "Полные ответы хранятся в текущем профиле браузера не более 7 дней. Дневные сводки хранятся до 30 дней и могут раскрывать отдельную запись, если за день было только одно заполнение. При включении истории текущее несохранённое заполнение (если оно есть) сохраняется в этом профиле браузера один раз, а будущие подходящие заполнения также будут сохраняться; ответы анкеты по-прежнему передаются процессу приложения Streamlit для расчёта. Это локальное хранение, а не аккаунт: человек с доступом к этому профилю браузера может увидеть историю. Отключение сохранения прекращает будущие сохранения, но не удаляет уже записанные данные; для этого используйте очистку истории.",
    "storage_opt_in_notice": "Локальное сохранение доступно только после явного согласия. Если вы его включите, текущее несохранённое заполнение (если оно есть) сохранится в этом профиле браузера один раз, а будущие подходящие заполнения также будут сохраняться. Результат анкеты рассчитывается процессом приложения Streamlit, а не только в этом браузере. Без согласия результат показывается в текущей сессии и не сохраняется.",
    "storage_off_notice": "История в браузере отключена. Результат останется доступен в текущей сессии, но не попадёт в историю.",
    "storage_existing_history_notice": "Сохранение отключено, но прежнюю историю этого браузера всё ещё можно посмотреть или удалить. Новые записи не будут сохраняться, пока вы снова не включите историю.",
    "storage_enabled_notice": "Перед отправкой: если история браузера включена, полная запись сохранится в этом профиле браузера не более чем на 7 дней. Дневная сводка хранится не более 30 дней.",
    "consent_required": "Чтобы сохранять записи, нажмите «Включить историю» во вкладке «Обзор» или «История». Анкетой можно пользоваться и без сохранения.",
    "saved_local_success": "Запись сохранена в этом браузере. Полные ответы хранятся не более 7 дней, дневные сводки — не более 30 дней.",
    "not_saved_success": "Результат готов. Он не был сохранён.",
    "about_heading": "О проекте",
    "about_text": "Fatigue Analysis — учебный проект команды из трёх школьников. Он помогает обратить внимание на привычки и частоту собственного ощущения усталости в течение учебного дня. Это не медицинский продукт.",
    "app_version": "Версия {version} · Кандидат Product & UX Evolution",
    "research_question": "Исследовательский вопрос",
    "research_question_text": "Как связаны самооценка продолжительности сна, учебной нагрузки, экранного времени для развлечений и частоты перерывов с частотой ощущения усталости у учащихся старших классов?",
    "research_plan_download": "Скачать план исследования",
    "method_table_heading": "Как ответы переводятся в оценки факторов",
    "method_factor": "Фактор",
    "method_answer": "Ответ",
    "method_points": "Баллы",
    "sleep_over_10_note": "По текущему правилу проекта диапазону более 10 часов присваивается 1 балл. Это проектное решение, которое не прошло клиническую проверку; его обоснование следует обсудить с руководителем проекта.",
    "method_no_causation": "Оценки факторов — это баллы, присвоенные отдельным ответам. Они не измеряют связь с усталостью и не устанавливают её причину.",
    "factor_answer": "Ваш ответ",
    "factor_rule": "Правило расчёта",
    "factor_meaning": "Что означает эта оценка",
    "factor_explanation": "Это балл, который выбранному ответу присваивает таблица правил проекта. Он описывает только данный ответ и не доказывает, что фактор вызвал усталость.",
    "next_step_heading": "Мой следующий небольшой шаг",
    "next_step_intro": "Выберите одну практическую идею, которую реально попробовать. Это необязательно: за отказ нет оценок или штрафов.",
    "next_step_choose": "Выберите следующий шаг",
    "next_step_save": "Подтвердить следующий шаг",
    "next_step_confirmed": "ВАШ ПОДТВЕРЖДЁННЫЙ СЛЕДУЮЩИЙ ШАГ",
    "next_step_tried": "Я попробовал(а) это",
    "next_step_saved": "Этот выбор будет привязан к заполнению, если включено сохранение истории в браузере. Иначе он останется только в текущей сессии.",
    "about_kicker": "ОБЗОР ПРОЕКТА",
    "about_scope_note": "Сервис носит образовательный характер: он не диагностирует усталость и не устанавливает медицинские причины.",
    "about_method_title": "Как работает анкета",
    "about_method_text": "Пять ответов используются для расчёта проектного балла и отдельных оценок привычек. Из библиотеки выбираются три практические рекомендации. Дополнительные вопросы для размышления не влияют на результат.",
    "next_step_marked": "Отмечено как выполненная попытка в этой сессии. Это личная заметка, а не оценка.",
    "next_step_not_marked": "Пока не отмечено как попробованное",
    "recommendation_titles": {
        "rec_sleep": "Сделайте распорядок более регулярным",
        "rec_workload": "Сделайте учебную нагрузку более управляемой",
        "rec_screen_time": "Обратите внимание на экранное время для развлечений",
        "rec_breaks": "Запланируйте естественную паузу во время длительных занятий",
        "rec_general_week": "Обращайте внимание на изменения в течение недели",
        "rec_general_change": "Выберите одно небольшое изменение",
        "rec_general_support": "Обратитесь к человеку, которому доверяете, если усталость сохраняется",
    },
    "recommendation_text": {
        "rec_sleep": "Обратите внимание на время, когда вы обычно ложитесь спать и просыпаетесь в учебные дни. Если режим заметно меняется, выберите одну небольшую часть вечернего или утреннего распорядка, которую реально сделать более постоянной. Категория сна в проекте отражает только выбранный вами диапазон. Она не объясняет, почему вы чувствуете усталость, и не назначает личную норму сна. Ориентир 8–10 часов используется в проекте для возраста 13–18 лет, но не является индивидуальной медицинской оценкой.",
        "rec_workload": "Запишите задания и учебные дела, которые сейчас занимают ваши мысли, а затем разделите одно большое задание на несколько небольших шагов. Выберите первый шаг, который можно начать, не пытаясь выполнить всё сразу. Если сроки накладываются друг на друга, можно обсудить приоритеты с учителем или взрослым, которому вы доверяете. Приложение фиксирует вашу субъективную оценку нагрузки, а не способности или объективную сложность учёбы.",
        "rec_screen_time": "В течение нескольких обычных учебных дней обратите внимание, как распределяется развлекательное экранное время между видео, играми и социальными сетями. Отделяйте его от времени за экраном для уроков и домашних заданий: в анкете спрашивается именно о развлечениях. Если вы решите что-то изменить, выберите небольшой реалистичный шаг, а не воспринимайте категорию как требование. Диапазоны экранного времени — категории проекта, а не медицинские ограничения; они не доказывают причину усталости.",
        "rec_breaks": "Подумайте, где естественно сделать паузу во время длительного занятия, например после упражнения или раздела текста. Во время перерыва можно встать, выпить воды или ненадолго переключить внимание с задания. Проект не предписывает единого расписания или длительности перерывов. Балл лишь отражает, как часто вы сообщили о перерывах; он не показывает, что именно перерывы объясняют усталость.",
        "rec_general_week": "В течение нескольких учебных дней обращайте внимание на свой распорядок и собственное ощущение энергии. Можно коротко отмечать после занятий, каким был день, не записывая имена и личные сведения. Сравните несколько дней, прежде чем говорить о закономерности. Несколько самоотчётов могут помочь понаблюдать за привычками, но их недостаточно, чтобы установить научную связь или причину.",
        "rec_general_change": "Выберите одно небольшое изменение, которое реально попробовать несколько дней: например, заранее записывать короткий список задач или выбирать естественный момент для паузы во время занятий. Пусть шаг будет конкретным и простым для запоминания. Необязательно менять несколько привычек сразу и не нужно себя оценивать, если план подходит не каждый день. Цель — наблюдение, а не соревнование или норматив.",
        "rec_general_support": "Если усталость возникает часто, долго сохраняется или мешает учёбе и повседневным делам, можно поговорить со взрослым, которому вы доверяете, с родителем или опекуном либо со школьным медицинским специалистом. Вы можете рассказать, что заметили в своём распорядке и самочувствии. Приложение не определяет медицинскую причину усталости, поэтому разговор с компетентным человеком уместнее, чем опора на балл приложения.",
    },
    "history_heading": "История и динамика",
    "history_caption": "Подробные ответы хранятся не более 7 дней. Дневные сводки — не более 30 дней на этом устройстве, если вы согласились на локальное хранение.",
    "period_filter": "Период отображения",
    "last_7_days": "Последние 7 дней",
    "last_30_days": "Последние 30 дней",
    "summary_entries": "Записей за период",
    "summary_mean_fatigue": "Средний балл частоты усталости",
    "summary_frequent": "Записей с частой усталостью",
    "trend_fatigue": "Средний балл частоты усталости по дням",
    "trend_factors": "Средние оценки факторов по дням",
    "stats_distribution_alt": "Количество сохранённых записей в каждой категории частоты усталости за выбранный период.",
    "trend_fatigue_alt": "Средний балл частоты усталости по каждому дню, за который есть сохранённые записи.",
    "trend_factors_alt": "Средние дневные оценки сна, учебной нагрузки, экранного времени для развлечений и перерывов.",
    "trend_insufficient": "Для полезного графика динамики нужно больше дневных наблюдений. Ниже при наличии показаны отдельные недавние записи.",
    "no_history_title": "Истории пока нет",
    "no_history_body": "После включения локального хранения, согласия и заполнения анкеты здесь появятся недавние записи и дневные сводки.",
    "last_result": "Последняя сохранённая запись на этом устройстве",
    "previous_result": "Предыдущая сохранённая запись",
    "change_up": "Средний дневной балл вырос на {amount} по сравнению с предыдущим доступным днём. Это описание сохранённых ответов, а не оценка здоровья.",
    "change_down": "Средний дневной балл снизился на {amount} по сравнению с предыдущим доступным днём. Это описание сохранённых ответов, а не оценка здоровья.",
    "change_same": "Средний дневной балл совпадает с предыдущим доступным днём.",
    "no_previous": "Одной сохранённой записи недостаточно для сравнения изменений.",
    "date_time": "Дата и время",
    "delete_heading": "Удалить недавнюю подробную запись",
    "delete_button": "Удалить выбранную запись",
    "clear_heading": "Очистить локальную историю и сводки",
    "clear_warning": "Будут удалены все подробные записи и дневные сводки с этого устройства. Отменить это действие нельзя.",
    "storage_policy_short": "Подробные ответы: 7 дней · Дневные сводки: 30 дней",
    "edit_answers": "Изменить мои ответы",
    "reset_answers": "Сбросить все ответы",
    "answers_reset": "Ответы сброшены. Можно начать заново.",
    "about_faq": "О проекте и часто задаваемые вопросы",
    "faq_storage_q": "Где хранятся ответы?",
    "faq_storage_a": "Заполнения хранятся в IndexedDB текущего профиля браузера. Подробные ответы сохраняются до 7 дней, дневные сводки — до 30 дней. Они не записываются в общую базу приложения и не синхронизируются между устройствами. Люди с доступом к этому профилю браузера могут увидеть историю. Очистка данных браузера может удалить записи.",
    "faq_method_q": "Определяет ли результат причину усталости?",
    "faq_method_a": "Нет. Общий балл рассчитывается только по ответу о частоте усталости. Оценки остальных факторов — отдельные правила для отдельных ответов; они не устанавливают статистическую связь или причину.",
    "faq_scope_q": "Это медицинский тест?",
    "faq_scope_a": "Нет. Это учебный инструмент для самооценки привычек, а не медицинский тест, диагноз или рекомендация по лечению.",
    "faq_team_q": "Кто разработал проект?",
    "faq_team_a": "Приложение разработано командой из трёх школьников в рамках учебного проекта. Роли участников описаны в документации команды.",
    "pdf_download": "Скачать результат в PDF",
    "pdf_unavailable": "Экспорт PDF недоступен: не найден шрифт с поддержкой Unicode. Экспорт CSV по-прежнему доступен.",
    "pdf_error": "Не удалось создать PDF: {error}",
    "theme_setting": "Тема",
    "theme_light": "Светлая",
    "theme_dark": "Тёмная",
    "text_setting": "Размер текста",
    "text_standard": "Обычный",
    "text_large": "Увеличенный",
    "density_setting": "Плотность интерфейса",
    "density_balanced": "Сбалансированная",
    "density_compact": "Компактная",
    "research_plan_note": "Инструменты исследовательской статистики и групповой экспорт данных пока отключены. Для них нужны одобрение школы, утверждённые процедуры согласия и разрешённый набор данных.",
    "returning_title": "С возвращением",
    "returning_last": "Последняя сохранённая запись на этом устройстве: {date}. Балл частоты усталости: {score}/4.",
})

TEXT["en"].update({
    "csv_language": "Export language",
    "pdf_app_version": "Application version",
    "pdf_page": "Page",
    "method_note": "Note",
    "factor_details": "See how this factor score was assigned",
    "disclaimer_heading": "Important limitations",
    "pdf_educational_note": "Educational self-reflection summary based on the answers selected in this session.",
    "pdf_created_at": "Report created",
    "pdf_date_format": "%B %d, %Y %H:%M",
    "ui_date_format": "%b %d, %Y %H:%M",
    "pdf_answers_heading": "Your questionnaire answers",
    "pdf_private_note": "This report contains the answers you selected. Save it only in a place you trust. It is not a medical assessment.",
    "no_recent_detail": "There are no detailed entries from the last 7 days. Older daily summaries may still be available in the 30-day view.",
    "settings_heading": "Display settings",
    "workload_score_values": {1: 0, 2: 0, 3: 1, 4: 2, 5: 2},
    "break_score_values": {1: 0, 2: 0, 3: 1, 4: 2, 5: 2},
})
TEXT["ru"].update({
    "csv_language": "Язык выгрузки",
    "pdf_app_version": "Версия приложения",
    "pdf_page": "Страница",
    "method_note": "Примечание",
    "factor_details": "Посмотреть, как рассчитана оценка фактора",
    "disclaimer_heading": "Важные ограничения",
    "pdf_educational_note": "Учебная сводка для самооценки по ответам, выбранным в этой сессии.",
    "pdf_created_at": "Дата создания отчёта",
    "pdf_date_format": "%d.%m.%Y %H:%M",
    "ui_date_format": "%d.%m.%Y %H:%M",
    "pdf_answers_heading": "Ваши ответы на вопросы анкеты",
    "pdf_private_note": "Этот отчёт содержит выбранные вами ответы. Сохраняйте его только в надёжном месте. Это не медицинская оценка.",
    "no_recent_detail": "Подробных записей за последние 7 дней нет. Более ранние дневные сводки могут быть доступны в режиме за 30 дней.",
    "settings_heading": "Настройки отображения",
    "workload_score_values": {1: 0, 2: 0, 3: 1, 4: 2, 5: 2},
    "break_score_values": {1: 0, 2: 0, 3: 1, 4: 2, 5: 2},
})




# Expanded recommendation library. Every entry is available in both locales.
TEXT["en"]["recommendation_titles"].update({
    "rec_sleep_consistency": "Make the evening routine more predictable",
    "rec_sleep_evening": "Create a calmer transition into the evening",
    "rec_sleep_review": "Reflect on your sleep pattern without judging it",
    "rec_workload_priorities": "Choose the next clear priority",
    "rec_workload_review": "Review what is already working in your study routine",
    "rec_screen_transition": "Make transitions away from entertainment screens easier",
    "rec_screen_awareness": "Notice when entertainment screens fit into your day",
    "rec_break_transition": "Attach a short pause to a natural stopping point",
    "rec_breaks_plan": "Keep a pause that already works for you",
    "rec_general_prepare": "Make tomorrow's first step easier to begin",
    "rec_general_reflect": "Separate what you noticed from what you assume",
    "rec_general_ask_help": "Ask for help clarifying one difficult task",
})
TEXT["en"]["recommendation_text"].update({
    "rec_sleep_consistency": "Choose one small part of your school-night routine that can stay reasonably consistent, such as when you start getting ready for bed. Keep the plan realistic around family routines, homework, and activities. This suggestion does not prescribe a sleep duration or imply that a schedule explains tiredness; it is simply an idea for making your routine easier to notice and repeat.",
    "rec_sleep_evening": "Think about what the last part of a school evening usually looks like. You could prepare school materials earlier, lower the number of last-minute decisions, or choose a quiet activity before bed. Pick only what fits your circumstances. The questionnaire records a broad time range and cannot evaluate sleep quality or identify why you feel tired.",
    "rec_sleep_review": "A response in the longer-sleep category is not automatically a problem and this app cannot interpret its reason. Consider whether your schedule changes across school days, weekends, or busy periods. If you have questions about your sleep or how you feel, discuss them with a parent, guardian, or qualified professional rather than treating this score as an explanation.",
    "rec_workload_priorities": "Write down the tasks you are carrying in your head, then mark which one has the nearest deadline or needs the next action. Choose a single starting point instead of trying to solve everything at once. If priorities are unclear, ask a teacher to explain what is most important. Your rating is a subjective impression, not a measure of ability or academic performance.",
    "rec_workload_review": "Notice one part of your current study routine that is already manageable. It might be a subject you plan ahead for, a time when you work comfortably, or a method that helps you remember tasks. Keeping useful routines can be as valuable as changing them. The app does not decide whether your workload is objectively too high or too low.",
    "rec_screen_transition": "If switching from entertainment to schoolwork feels difficult, choose a simple transition cue: finish the current video, put the device aside, or open the exact assignment you plan to start. Avoid treating the questionnaire's time bands as rules. The result does not measure content, context, or the effect of screen use on fatigue.",
    "rec_screen_awareness": "Your selected category is relatively low within this project's broad groups, so there is no need to reduce it just because an app displays a result. You can simply notice when entertainment screen use happens and whether it fits comfortably around your other plans. The question excludes screens used for schoolwork and does not assess the quality of either activity.",
    "rec_break_transition": "Attach a short pause to a natural stopping point, such as finishing a problem, paragraph, or study section. A clear cue can make it easier to remember to pause without following a rigid timer. The project does not define a medically required break length, and the score only represents the answer you selected.",
    "rec_breaks_plan": "If you already take breaks often, notice which part of that routine makes it easy to return to your work. You might keep using a natural cue, such as completing one section before pausing. There is no need to add more breaks just to improve an app score; this category describes your response and is not a performance target.",
    "rec_general_prepare": "Before ending a study session, write down the first small action for the next one and put the necessary materials somewhere easy to find. A clear starting point can reduce the effort of deciding what to do next. Keep the note private and simple; the application does not need names, class details, or personal explanations.",
    "rec_general_reflect": "After a few different school days, separate what you directly noticed from what you think might explain it. For example, 'I had two assignments due' is an observation, while 'that caused my fatigue' is a hypothesis. This distinction helps keep personal reflection honest. A small number of self-reports cannot establish a scientific relationship or cause.",
    "rec_general_ask_help": "If one assignment, instruction, or deadline is hard to understand, ask a teacher, classmate, or trusted adult a specific question about the next step. You do not need to share private information with the app. Getting clarification is a practical study strategy, not a judgement about your ability.",
})
TEXT["ru"]["recommendation_titles"].update({
    "rec_sleep_consistency": "Сделайте вечерний распорядок более предсказуемым",
    "rec_sleep_evening": "Организуйте более спокойный переход к вечеру",
    "rec_sleep_review": "Обратите внимание на режим сна без самооценки",
    "rec_workload_priorities": "Определите ближайший понятный приоритет",
    "rec_workload_review": "Отметьте, что уже работает в вашем учебном распорядке",
    "rec_screen_transition": "Упростите переход от развлечений к учёбе",
    "rec_screen_awareness": "Замечайте, когда экранные развлечения занимают время",
    "rec_break_transition": "Свяжите короткую паузу с естественным завершением задачи",
    "rec_breaks_plan": "Сохраните перерывы, которые уже вам подходят",
    "rec_general_prepare": "Подготовьте первый шаг на следующий учебный день",
    "rec_general_reflect": "Отделяйте наблюдения от предположений",
    "rec_general_ask_help": "Попросите помочь разобраться с одной сложной задачей",
})
TEXT["ru"]["recommendation_text"].update({
    "rec_sleep_consistency": "Выберите одну небольшую часть распорядка перед учебным днём, которую реально поддерживать более-менее регулярно, например время начала подготовки ко сну. Учитывайте семейный распорядок, домашние задания и занятия. Эта идея не назначает норму сна и не утверждает, что режим объясняет усталость: она лишь помогает замечать и повторять привычные действия.",
    "rec_sleep_evening": "Подумайте, как обычно проходит последняя часть учебного вечера. Возможно, школьные материалы можно подготовить заранее, сократить количество дел в последнюю минуту или выбрать спокойное занятие перед сном. Выбирайте только то, что подходит вашим обстоятельствам. Анкета фиксирует широкий диапазон продолжительности сна, но не оценивает его качество и не определяет причину усталости.",
    "rec_sleep_review": "Ответ в категории более продолжительного сна сам по себе не означает проблему, а приложение не может объяснить его причину. Обратите внимание, меняется ли распорядок в учебные дни, выходные или напряжённые периоды. Если вас беспокоит сон или самочувствие, обсудите это с родителем, опекуном или квалифицированным специалистом, а не воспринимайте балл как объяснение.",
    "rec_workload_priorities": "Запишите задания, о которых постоянно думаете, и отметьте то, у которого ближайший срок или для которого уже понятен следующий шаг. Выберите одну точку начала вместо попытки решить всё сразу. Если приоритеты непонятны, попросите учителя уточнить, что важнее. Ваша оценка отражает субъективное впечатление, а не способности или успеваемость.",
    "rec_workload_review": "Обратите внимание на одну часть учебного распорядка, которая уже кажется посильной. Это может быть предмет, к которому вы заранее готовитесь, удобное время занятий или способ записывать задания. Поддерживать полезные привычки не менее важно, чем что-то менять. Приложение не определяет, слишком ли высока или низка объективная учебная нагрузка.",
    "rec_screen_transition": "Если сложно переключиться с развлечений на учёбу, выберите простой сигнал перехода: закончить текущее видео, отложить устройство или открыть конкретное задание, с которого планируете начать. Не воспринимайте диапазоны анкеты как обязательные нормы. Результат не учитывает содержание, обстоятельства и влияние экранного времени на усталость.",
    "rec_screen_awareness": "Выбранная категория относительно невысока в рамках широких диапазонов проекта, поэтому сокращать экранное время только ради балла не нужно. Можно просто замечать, когда происходят развлечения за экраном и насколько они вписываются в остальные планы. Вопрос не учитывает использование экранов для учёбы и не оценивает качество занятий.",
    "rec_break_transition": "Свяжите короткую паузу с естественным завершением задачи, например упражнения, абзаца или раздела. Понятный сигнал помогает вспомнить о перерыве без жёсткого таймера. Проект не устанавливает медицински необходимую длительность пауз, а оценка отражает только выбранный вами ответ.",
    "rec_breaks_plan": "Если вы уже часто делаете перерывы, обратите внимание, что помогает вам после них возвращаться к занятиям. Можно сохранить привычный сигнал, например завершение одного раздела перед паузой. Не нужно добавлять перерывы только ради улучшения балла: эта категория описывает ответ, а не цель или оценку продуктивности.",
    "rec_general_prepare": "Перед завершением учебного занятия запишите первое небольшое действие для следующего раза и положите нужные материалы в доступное место. Понятное начало может уменьшить усилия на решение, с чего приступить. Запись должна быть простой и личной: приложению не нужны имена, сведения о классе или личные объяснения.",
    "rec_general_reflect": "После нескольких разных учебных дней отделяйте то, что вы действительно заметили, от предположений о причинах. Например, «у меня было два задания со сроком сдачи» — наблюдение, а «это вызвало усталость» — гипотеза. Такое различие помогает сохранять точность размышлений. Небольшое число самоотчётов не доказывает научную связь или причину.",
    "rec_general_ask_help": "Если задание, инструкция или срок сдачи непонятны, задайте учителю, однокласснику или взрослому, которому доверяете, конкретный вопрос о следующем шаге. Не нужно сообщать приложению личные сведения. Уточнить задачу — обычный учебный приём, а не оценка ваших способностей.",
})

REFLECTION_COPY = {
    "en": {
        "reflection_heading": "Optional reflection questions",
        "reflection_intro": "These extra prompts are for personal reflection only. They are not scored, included in research analysis, exported, or saved to history.",
        "reflection_time": "When do you most notice low energy during a school day?",
        "reflection_time_options": {"morning": "In the morning", "midday": "Around midday", "afternoon": "In the afternoon", "varies": "It varies", "unsure": "Not sure"},
        "reflection_focus": "What most often interrupts your focus while studying?",
        "reflection_focus_options": {"notifications": "Notifications or messages", "noise": "Background noise", "switching": "Switching between tasks", "starting": "Getting started", "varies": "It varies"},
        "reflection_support": "Which small adjustment sounds easiest to try?",
        "reflection_support_options": {"prepare": "Prepare study materials first", "first_step": "Write down the first task", "pause": "Choose a natural pause", "distractions": "Move a distraction out of reach", "ask": "Ask someone to clarify a task"},
        "reflection_privacy": "These answers remain only in the current page session and are cleared when the session is reset.",
        "recommendation_catalogue_heading": "Explore more practical ideas",
        "recommendation_catalogue_intro": "The three suggestions above are selected for your answers. You can also browse the wider idea library and choose any item as your personal next step.",
        "recommendation_library_label": "Choose an idea from the full library",
        "reflection_saved_note": "Optional reflection answers do not change this result and are not included in exports or saved history.",
        "pdf_completed_at": "Questionnaire completed",
        "pdf_next_step": "My selected next step",
        "csv_completed_at": "Questionnaire completed (local time)",
        "csv_next_step": "Selected personal next step",
        "faq_items": [
            ("How long is information kept?", "In local mode, detailed answers are retained for up to 7 days and daily summaries for up to 30 days. Public mode does not save responses."),
            ("Do the extra reflection questions affect my score?", "No. They are optional prompts for personal reflection. They do not enter the five-question scoring method, research dataset, exports, or persistent history."),
            ("Can I compare my result with other students?", "No. The application has no student accounts, ranking, or participant-comparison feature. Do not enter identifying information."),
            ("Has the research study started?", "No real student data collection is enabled. School and supervisor approval and all required consent and assent procedures must be completed first."),
            ("What does the 0–4 score represent?", "It is a numeric transformation of the answer to the fifth question about self-reported fatigue frequency. It is not a clinical severity scale."),
        ],
    },
    "ru": {
        "reflection_heading": "Дополнительные вопросы для самоанализа",
        "reflection_intro": "Эти вопросы предназначены только для личных размышлений. Они не оцениваются, не участвуют в исследовательском анализе, не экспортируются и не сохраняются в истории.",
        "reflection_time": "В какое время учебного дня вы чаще всего замечаете снижение энергии?",
        "reflection_time_options": {"morning": "Утром", "midday": "Около середины дня", "afternoon": "Во второй половине дня", "varies": "По-разному", "unsure": "Трудно сказать"},
        "reflection_focus": "Что чаще всего мешает сосредоточиться во время учёбы?",
        "reflection_focus_options": {"notifications": "Уведомления или сообщения", "noise": "Посторонний шум", "switching": "Переключение между задачами", "starting": "Сложно начать", "varies": "По-разному"},
        "reflection_support": "Какое небольшое изменение проще всего попробовать?",
        "reflection_support_options": {"prepare": "Сначала подготовить учебные материалы", "first_step": "Записать первое задание", "pause": "Выбрать естественный момент для паузы", "distractions": "Убрать отвлекающий предмет подальше", "ask": "Попросить объяснить непонятную задачу"},
        "reflection_privacy": "Ответы остаются только в текущей сессии страницы и очищаются при сбросе сессии.",
        "recommendation_catalogue_heading": "Больше практических идей",
        "recommendation_catalogue_intro": "Три рекомендации выше подобраны с учётом ваших ответов. Также можно изучить расширенную библиотеку и выбрать любую идею в качестве следующего шага.",
        "recommendation_library_label": "Выберите идею из полной библиотеки",
        "reflection_saved_note": "Дополнительные ответы не меняют результат и не включаются в экспорт или сохранённую историю.",
        "pdf_completed_at": "Дата заполнения анкеты",
        "pdf_next_step": "Выбранный следующий шаг",
        "csv_completed_at": "Дата заполнения анкеты (местное время)",
        "csv_next_step": "Выбранный личный следующий шаг",
        "faq_items": [
            ("Как долго хранятся данные?", "В локальном режиме подробные ответы хранятся до 7 дней, а дневные сводки — до 30 дней. Публичный режим не сохраняет ответы."),
            ("Влияют ли дополнительные вопросы на балл?", "Нет. Это необязательные вопросы для самоанализа. Они не входят в методику из пяти вопросов, исследовательский набор данных, экспорт или постоянную историю."),
            ("Можно ли сравнить свой результат с результатами других учеников?", "Нет. В приложении нет аккаунтов учащихся, рейтингов или сравнения участников. Не вводите идентифицирующую информацию."),
            ("Началось ли исследование?", "Сбор реальных данных учащихся не включён. Сначала необходимо получить одобрение школы и руководителя исследования, а также все необходимые согласия."),
            ("Что означает балл от 0 до 4?", "Это числовое преобразование ответа на пятый вопрос о частоте самостоятельно отмечаемой усталости. Это не клиническая шкала тяжести."),
        ],
    },
}
TEXT["en"].update(REFLECTION_COPY["en"])
TEXT["ru"].update(REFLECTION_COPY["ru"])



TEXT["en"].update({
    "summary_common_category": "Most common fatigue category",
    "summary_top_factor": "Highest average factor score",
    "summary_top_factor_caption": "Based on weighted daily factor averages; ties are shown together.",
    "record_details_heading": "Inspect a saved entry",
    "record_details_intro": "Detailed answers are available only within the seven-day raw-record retention window.",
    "record_answer_label": "Selected answer",
    "confirm_delete_entry": "I confirm that I want to delete this specific entry.",
    "delete_entry_confirm_required": "Confirm the selected entry before deleting it.",
    "factor_trend_heading": "Routine-factor averages over time",
    "factor_trend_note": "Each line shows the daily average of the project's 0–2 rule-based factor score. These are not clinical measurements.",
    "record_compare_lower": "Your latest self-reported fatigue-frequency score is lower than the previous entry by {amount} point(s). This compares selected answers only; it is not a health assessment.",
    "record_compare_higher": "Your latest self-reported fatigue-frequency score is higher than the previous entry by {amount} point(s). This compares selected answers only; it is not a health assessment.",
    "record_compare_same": "The latest and previous entries have the same self-reported fatigue-frequency score.",
})
TEXT["ru"].update({
    "summary_common_category": "Самая частая категория усталости",
    "summary_top_factor": "Наибольшая средняя оценка фактора",
    "summary_top_factor_caption": "Рассчитано по средним дневным оценкам с учётом числа записей; равные значения показаны вместе.",
    "record_details_heading": "Просмотр сохранённой записи",
    "record_details_intro": "Подробные ответы доступны только в течение семидневного срока хранения исходных записей.",
    "record_answer_label": "Выбранный ответ",
    "confirm_delete_entry": "Подтверждаю удаление именно этой записи.",
    "delete_entry_confirm_required": "Перед удалением подтвердите выбранную запись.",
    "factor_trend_heading": "Средние оценки факторов во времени",
    "factor_trend_note": "Каждая линия показывает среднее дневное значение проектной оценки фактора от 0 до 2. Это не медицинские измерения.",
    "record_compare_lower": "В последней записи балл частоты самостоятельно отмечаемой усталости ниже предыдущего на {amount} пункт(а). Это сравнение выбранных ответов, а не оценка здоровья.",
    "record_compare_higher": "В последней записи балл частоты самостоятельно отмечаемой усталости выше предыдущего на {amount} пункт(а). Это сравнение выбранных ответов, а не оценка здоровья.",
    "record_compare_same": "В последней и предыдущей записях совпадает балл частоты самостоятельно отмечаемой усталости.",
})

# Structured presentation copy for the 0.4.0 recommendation cards.
# These additions describe the rule that selected an idea; they do not change scoring.
_RECOMMENDATION_FIRST_STEPS = {
    "en": {
        "rec_sleep": "Write down the bedtime and wake-up time that currently feels realistic on a school night.",
        "rec_workload": "List the tasks on your mind and split one of them into two or three smaller actions.",
        "rec_screen_time": "For one typical day, notice which entertainment activities take most of your screen time.",
        "rec_breaks": "Choose one natural stopping point in a longer study session where a short pause could fit.",
        "rec_general_week": "Make one brief, non-identifying note about how a school day felt on a few different days.",
        "rec_general_change": "Choose one small adjustment that feels practical to try for a few days.",
        "rec_general_support": "If tiredness continues or interferes with daily life, think of a trusted adult you could talk with.",
        "rec_sleep_consistency": "Choose one small part of your evening routine that you could keep reasonably consistent.",
        "rec_sleep_evening": "Prepare one school item earlier in the evening so the end of the day feels less rushed.",
        "rec_sleep_review": "Notice whether your sleep schedule differs between school nights and days off, without judging it.",
        "rec_workload_priorities": "Write down your current tasks and mark the one with the nearest deadline or clearest next action.",
        "rec_workload_review": "Write down one part of your current study routine that already feels manageable.",
        "rec_screen_transition": "Choose a simple cue for switching from entertainment to the school task you want to start.",
        "rec_screen_awareness": "Notice when entertainment screen use happens during one typical day; no change is required.",
        "rec_break_transition": "Choose a natural stopping point, such as finishing one exercise, to remind yourself to pause.",
        "rec_breaks_plan": "Notice what helps you return to your work after a pause and keep that part of your routine.",
        "rec_general_prepare": "Write down the first small action for your next study session before you finish the current one.",
        "rec_general_reflect": "Write one thing you directly noticed and, separately, one possible explanation.",
        "rec_general_ask_help": "Turn one unclear assignment instruction or deadline into a specific question for someone who can help.",
    },
    "ru": {
        "rec_sleep": "Запишите время отхода ко сну и пробуждения, которое сейчас выглядит реалистичным в учебный день.",
        "rec_workload": "Перечислите дела, о которых думаете, и разделите одно из них на две-три небольшие задачи.",
        "rec_screen_time": "В течение одного обычного дня обратите внимание, какие развлечения занимают больше всего экранного времени.",
        "rec_breaks": "Выберите естественный момент во время длительного занятия, когда можно сделать короткую паузу.",
        "rec_general_week": "В несколько разных учебных дней сделайте короткую заметку о том, как прошёл день, не записывая личные данные.",
        "rec_general_change": "Выберите одно небольшое изменение, которое реально попробовать в течение нескольких дней.",
        "rec_general_support": "Если усталость сохраняется или мешает повседневной жизни, подумайте, с каким взрослым, которому доверяете, можно поговорить.",
        "rec_sleep_consistency": "Выберите одну небольшую часть вечернего распорядка, которую получится поддерживать более-менее регулярно.",
        "rec_sleep_evening": "Подготовьте одну необходимую для школы вещь заранее, чтобы конец дня был менее суматошным.",
        "rec_sleep_review": "Без самооценки отметьте, отличается ли режим сна в учебные дни и выходные.",
        "rec_workload_priorities": "Запишите текущие задания и отметьте то, у которого ближайший срок или самый понятный следующий шаг.",
        "rec_workload_review": "Запишите одну часть учебного распорядка, которая уже кажется посильной.",
        "rec_screen_transition": "Выберите простой сигнал, который поможет переключиться с развлечений на выбранное учебное задание.",
        "rec_screen_awareness": "В течение одного обычного дня замечайте, когда используете экраны для развлечений; ничего менять не обязательно.",
        "rec_break_transition": "Выберите естественный момент, например завершение одного упражнения, который будет напоминать о паузе.",
        "rec_breaks_plan": "Обратите внимание, что помогает возвращаться к занятиям после паузы, и сохраните эту часть распорядка.",
        "rec_general_prepare": "Перед завершением текущего занятия запишите первое небольшое действие для следующего раза.",
        "rec_general_reflect": "Отдельно запишите одно непосредственное наблюдение и одно возможное объяснение.",
        "rec_general_ask_help": "Превратите одну непонятную инструкцию или дату сдачи в конкретный вопрос человеку, который может помочь.",
    },
}

for _lang, _first_steps in _RECOMMENDATION_FIRST_STEPS.items():
    TEXT[_lang].update({
        "recommendation_first_steps": _first_steps,
        "recommendation_why_factor": (
            "This idea is linked to your answer for {factor}: {answer}. It does not mean that this factor caused fatigue."
            if _lang == "en" else
            "Эта идея связана с вашим ответом о параметре «{factor}»: {answer}. Это не означает, что данный фактор вызвал усталость."
        ),
        "recommendation_why_support": (
            "You selected “{answer}” for how often you felt tired. This suggestion is a general reminder to seek a conversation if the feeling persists."
            if _lang == "en" else
            "В вопросе о частоте усталости вы выбрали вариант «{answer}». Это общее напоминание о возможности поговорить с человеком, которому вы доверяете, если ощущение сохраняется."
        ),
        "recommendation_why_general": (
            "This is a general reflection idea included as a practical option. It is not based on a diagnosis or a claim about the cause of fatigue."
            if _lang == "en" else
            "Это общая идея для самоанализа, предложенная как практический вариант. Она не основана на диагнозе или утверждении о причине усталости."
        ),
        "recommendation_step_label": "A small first step" if _lang == "en" else "Небольшой первый шаг",
        "recommendation_reason_label": "Why this idea is shown" if _lang == "en" else "Почему показана эта идея",
        "recommendation_details_label": "More context" if _lang == "en" else "Подробнее",
        "result_explanation_heading": "How to read this result" if _lang == "en" else "Как понимать результат",
        "factor_scores_note": (
            "Each routine factor has its own project score (0–2). These scores are not added to the overall fatigue-frequency score."
            if _lang == "en" else
            "У каждого фактора есть отдельная проектная оценка (0–2). Эти оценки не складываются в общий балл частоты усталости."
        ),
        "chart_sample_note": (
            "Saved check-ins: {entries}. Days with records: {days}. This is a personal description, not a research sample."
            if _lang == "en" else
            "Сохранённых заполнений: {entries}. Дней с данными: {days}. Это личное описание, а не исследовательская выборка."
        ),
        "processing_notice": (
            "Your current answers are sent to the Streamlit app process for scoring and result generation. Browser history is a separate optional feature: after your consent, enabling history saves the current unsaved check-in (if any) exactly once in IndexedDB in this browser profile, and future eligible check-ins are saved too (detailed entries up to 7 days; daily summaries up to 30 days). It is not an account or cross-device sync."
            if _lang == "en" else
            "Текущие ответы передаются процессу приложения Streamlit для расчёта и формирования результата. История браузера — отдельная необязательная функция: после вашего согласия включение истории сохраняет текущее несохранённое заполнение (если оно есть) ровно один раз в IndexedDB этого профиля браузера, а будущие подходящие заполнения также сохраняются (подробные записи — до 7 дней, дневные сводки — до 30 дней). Это не аккаунт и не синхронизация между устройствами."
        ),
        "faq_processing_q": "Are my current answers processed on this device only?" if _lang == "en" else "Текущие ответы обрабатываются только на моём устройстве?",
        "faq_processing_a": (
            "No. The current answers are sent to the Streamlit Python process so it can calculate and display the result. If you opt in to browser history, a copy of the result is then stored in IndexedDB in the current browser profile. Previously saved history is read and displayed in the browser component."
            if _lang == "en" else
            "Нет. Текущие ответы передаются Python-процессу Streamlit, чтобы приложение рассчитало и показало результат. Если вы включили историю, копия результата затем сохраняется в IndexedDB текущего профиля браузера. Ранее сохранённая история читается и отображается в браузерном компоненте."
        ),
    })

TEXT["ru"]["browser_history_notice"] = TEXT["ru"]["processing_notice"]
TEXT["en"]["browser_history_notice"] = TEXT["en"]["processing_notice"]
TEXT["ru"]["faq_storage_a"] = (
    "История сохраняется в IndexedDB текущего профиля браузера только после явного согласия. Включение истории сохраняет текущее несохранённое заполнение (если оно есть) ровно один раз, а затем будущие подходящие заполнения. Подробные ответы хранятся до 7 дней, дневные сводки — до 30 дней. История не записывается в общую базу приложения и не синхронизируется между устройствами. Другие люди с доступом к этому профилю могут увидеть записи. Очистка данных браузера может удалить историю."
)
TEXT["en"]["faq_storage_a"] = (
    "History is stored in IndexedDB in the current browser profile only after explicit consent. Enabling history saves the current unsaved check-in (if any) exactly once, then future eligible check-ins are saved too. Detailed answers are retained for up to 7 days and daily summaries for up to 30 days. History is not written to the app's shared database and does not sync across devices. Anyone with access to this browser profile may view the entries. Clearing browser data may remove the history."
)
TEXT["ru"]["faq_items"] = [*TEXT["ru"]["faq_items"], (TEXT["ru"]["faq_processing_q"], TEXT["ru"]["faq_processing_a"])]
TEXT["en"]["faq_items"] = [*TEXT["en"]["faq_items"], (TEXT["en"]["faq_processing_q"], TEXT["en"]["faq_processing_a"])]
