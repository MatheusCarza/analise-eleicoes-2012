"""Dados estáticos extraídos manualmente dos dois planos de governo (PDFs oficiais,
eleições municipais de São Paulo, 2012). Não há parsing de PDF em runtime: o conteúdo
já foi lido e transcrito para estas estruturas.

concreteness — rotulado à mão a partir da leitura integral dos dois documentos,
usando um teste operacional (não "o quanto soa concreto"), reauditado uma vez após
constatação de que o formato do documento (lista numerada vs. texto corrido) estava
enviesando o julgamento inicial — ver nota na aba Metodologia do app:
  3 = o item cita pelo menos um: (a) instituição/programa/lei NOVA e nomeada a ser
      criada; (b) meta ou mecanismo numérico/quantificável; (c) instrumento EXISTENTE
      e nomeado sobre o qual incide uma ação verificável (revisar, atualizar,
      regulamentar). Ex.: "Procon Municipal" (a), "tarifa proporcional... valor
      mínimo e máximo" (b), "atualizar o Plano Diretor" (c).
  2 = verbo direcional genérico (ampliar, incentivar, fomentar, promover, priorizar,
      fortalecer, aprimorar) aplicado a um objeto genérico, sem nomear mecanismo ou
      meta específica. Ex.: "fortalecer a rede de saúde mental".
  1 = frase de valor, sem verbo de ação sobre um objeto concreto. Ex.: "Governo da
      Verdade".
"""

from dataclasses import dataclass, field
from typing import Literal

ContentType = Literal["operational_proposal", "principle", "objective", "directive"]


@dataclass(frozen=True)
class ContentUnit:
    candidate: str
    theme: str
    content_type: ContentType
    concreteness: int
    text: str
    source_section: str
    tags: tuple[str, ...] = field(default_factory=tuple)


CANDIDATES = {
    "russomanno": {
        "name": "Celso Russomanno",
        "party": "PRB",
        "coalition": "Por uma Nova São Paulo (PRB, PTB, PT do B, PTN, PHS, PRP)",
    },
    "chalita": {
        "name": "Gabriel Chalita",
        "party": "PMDB",
        "coalition": "São Paulo em 1º Lugar",
    },
}

THEMES = {
    "educacao": "Educação",
    "saude": "Saúde",
    "transporte_mobilidade": "Transporte e Mobilidade",
    "meio_ambiente": "Meio Ambiente",
    "habitacao": "Habitação",
    "cultura_esporte_juventude": "Cultura, Esporte e Juventude",
    "desenvolvimento_economico": "Desenvolvimento Econômico e Emprego",
    "gestao_estrategia_municipal": "Estratégia e Gestão Municipal",
    "seguranca": "Segurança",
    "cidadania_atendimento": "Respeito ao Cidadão / Atendimento",
    "governanca_geral": "Governança e Princípios Gerais",
}

THEME_DESCRIPTIONS = {
    "educacao": "Rede escolar, creches e CEUs, alfabetização de adultos, e políticas para profissionais da educação.",
    "saude": "UBS, hospitais, atendimento domiciliar, saúde mental e programas de prevenção.",
    "transporte_mobilidade": "Ônibus, metrô, ciclovias, trânsito, tarifas e acessibilidade urbana.",
    "meio_ambiente": "Coleta de lixo, reciclagem, áreas verdes, saneamento e sustentabilidade.",
    "habitacao": "Moradia social, regularização fundiária, reurbanização de áreas de risco e planejamento urbano (inclui o Plano Diretor).",
    "cultura_esporte_juventude": "Equipamentos culturais, eventos, esporte de base e programas para a juventude.",
    "desenvolvimento_economico": "Turismo, empreendedorismo, geração de emprego e revitalização econômica de áreas urbanas (inclui o centro).",
    "gestao_estrategia_municipal": "Estrutura administrativa da prefeitura, funcionalismo público, descentralização via subprefeituras e coordenação entre secretarias.",
    "seguranca": "Guarda Civil Metropolitana, monitoramento, iluminação pública e prevenção à violência.",
    "cidadania_atendimento": "Atendimento ao cidadão, defesa do consumidor, transparência e prestação de contas.",
    "governanca_geral": "Catch-all para princípios, objetivos e diretrizes de governo sem foco setorial específico — é onde a maior parte do conteúdo conceitual do Chalita está concentrada.",
}

BRANDED_TERMS = {
    "russomanno": [
        "Programa Administração Inteligente",
        "Programa Promover Saúde",
        "Centro de Controle e Ação Municipal",
        "Incubadora da Esperança",
        "Uma Nova História para São Paulo",
    ],
    "chalita": [
        "São Paulo do Século XXI",
        "São Paulo em 1º Lugar",
        "PMDB ouve os bairros",
        "Governo da Verdade",
        "Governo do Acolhimento",
    ],
}

_P = "operational_proposal"

RUSSOMANNO_UNITS: list[ContentUnit] = [
    # 01. EDUCAÇÃO
    ContentUnit("russomanno", "educacao", _P, 3, "Ampliar a oferta de vagas e unidades da rede CEU.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 2, "Qualificar o padrão de atuação dos CEUs, ampliando sua ação cultural e esportiva junto às comunidades.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 3, "Aumentar o tempo de permanência da criança na escola, com implantação gradativa do período integral.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 3, "Aumentar o número de vagas nas creches diretas e indiretas.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 3, "Construir e ampliar o número de creches, inclusive verticais.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 3, "Revisar o regime de progressão continuada e a promoção automática.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 2, "Informatizar todo o sistema de educação municipal.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 2, "Valorizar o profissional de educação, oferecendo qualificação, plano de carreiras e melhores condições de trabalho.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 2, "Intensificar programa para alfabetização de adultos.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 2, "Ampliar a rede de escolas capacitadas para atender pessoas com deficiência e/ou mobilidade reduzida.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 3, "Implantar o Programa Administração Inteligente para racionalizar a distribuição de uniformes escolares/didáticos e o programa de distribuição de leite.", "01. EDUCAÇÃO"),
    ContentUnit("russomanno", "educacao", _P, 3, "Implantar a Universidade Livre da Terceira Idade.", "01. EDUCAÇÃO"),

    # 02. SAÚDE
    ContentUnit("russomanno", "saude", _P, 3, "Implantar o \"Programa Promover Saúde\", com ações intersetoriais para melhorar a qualidade de vida e saúde da população.", "02. SAÚDE"),
    ContentUnit("russomanno", "saude", _P, 3, "Informatizar e otimizar o sistema de saúde pública via Programa Administração Inteligente, integrando informações médicas entre unidades.", "02. SAÚDE"),
    ContentUnit("russomanno", "saude", _P, 2, "Fortalecer a rede de saúde mental com atenção a usuários de drogas, inclusive suporte à família.", "02. SAÚDE"),
    ContentUnit("russomanno", "saude", _P, 3, "Criar programa municipal de convênio com escolas de saúde para estágios e residências nos equipamentos de saúde municipal.", "02. SAÚDE"),
    ContentUnit("russomanno", "saude", _P, 3, "Organizar a distribuição de medicamentos com transparência, revisando com frequência a lista oferecida.", "02. SAÚDE"),
    ContentUnit("russomanno", "saude", _P, 3, "Ampliar o atendimento domiciliar (saúde da família, hospital em casa, deficientes, acompanhante do idoso).", "02. SAÚDE"),
    ContentUnit("russomanno", "saude", _P, 3, "Reformular e ampliar os programas de atendimento à gestante e ao recém-nascido.", "02. SAÚDE"),
    ContentUnit("russomanno", "saude", _P, 3, "Ampliar e integrar a rede de saúde (UBS, ambulatórios, hospitais, vigilâncias), adequando equipe e horário por região.", "02. SAÚDE"),

    # 03. TRANSPORTE, MOBILIDADE URBANA E ACESSIBILIDADE
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Planejar e ampliar o transporte público integrado, investindo em novos corredores e terminais de ônibus.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Renovar e modernizar ônibus e micro-ônibus, com propulsão híbrida e ar-condicionado.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Dotar toda a frota de ônibus de acessibilidade, ampliando a rede Atende.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Instituir tarifa proporcional ao percurso utilizado, com valor mínimo e máximo.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Instalar novas ciclovias com integração intermodal.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Modernizar equipamentos e tecnologia de tráfego (semáforos inteligentes, monitoramento de corredores).", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 2, "Dotar a CET de estrutura tecnológica para atender às necessidades de trânsito da cidade.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 2, "Viabilizar estudos para implantação do veículo leve sobre trilhos (VLT).", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 2, "Criar áreas alternativas de logística e distribuição de mercadorias na cidade.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Criar incentivos para construção de estacionamentos subterrâneos perto de terminais/metrô.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Reformular a inspeção veicular, com devolução integral da taxa cobrada.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Regulamentar em definitivo o motofrete, ampliando o número de corredores exclusivos.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Implantar sinalização acessível em calçadas, vias e parques.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Readequar a sinalização das vias com informação inteligente sobre trânsito e vias alternativas.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Criar programa permanente de educação de trânsito.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),
    ContentUnit("russomanno", "transporte_mobilidade", _P, 3, "Viabilizar novo sistema de transporte por táxi, com subsídio ao combustível e alteração de tarifas.", "03. TRANSPORTE, MOBILIDADE E ACESSIBILIDADE"),

    # 04. MEIO AMBIENTE E ECOLOGIA
    ContentUnit("russomanno", "meio_ambiente", _P, 3, "Implantar sistema de recolhimento de resíduos em dias pré-estabelecidos.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 3, "Ampliar a rede de Ecopontos.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 3, "Utilizar Ecopontos em comunidades carentes para prevenção de enchentes.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 3, "Subsidiar novo programa de reciclagem e educação ambiental via subprefeituras.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 3, "Implementar nova estratégia de destinação de resíduos aplicando créditos de carbono.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 2, "Priorizar a criação de novas áreas verdes e ampliar a manutenção de praças e parques.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 3, "Implantar cronograma eficiente de limpeza de córregos e galerias no município.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 2, "Incentivar as calçadas verdes e a arborização de ruas.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 2, "Aplicar critérios ambientais e de sustentabilidade a todas as ações da prefeitura.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 2, "Incentivar o uso de energias alternativas e renováveis em áreas públicas municipais.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 3, "Incentivar ETEs e micro-ETEs para tratamento de águas residuais e coleta de água de chuva em prédios públicos.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 2, "Ampliar o conceito da Lei Cidade Limpa, com novos critérios para o mobiliário urbano.", "04. MEIO AMBIENTE E ECOLOGIA"),
    ContentUnit("russomanno", "meio_ambiente", _P, 3, "Ampliar a quantidade de equipamentos de recolhimento de lixo nas ruas de São Paulo.", "04. MEIO AMBIENTE E ECOLOGIA"),

    # 05. HABITAÇÃO
    ContentUnit("russomanno", "habitacao", _P, 2, "Reurbanizar as comunidades, disponibilizando os equipamentos públicos necessários a uma vida mais cidadã.", "05. HABITAÇÃO"),
    ContentUnit("russomanno", "habitacao", _P, 3, "Intervir em áreas degradadas para construir moradias sociais e reassentar famílias em áreas impróprias e de risco.", "05. HABITAÇÃO"),
    ContentUnit("russomanno", "habitacao", _P, 2, "Criar condições para regularização de terrenos populares e interferir na urbanização local.", "05. HABITAÇÃO"),
    ContentUnit("russomanno", "habitacao", _P, 3, "Mapear edificações urbanas no centro para implantar condomínios profissionais e sociais.", "05. HABITAÇÃO", tags=("centro",)),
    ContentUnit("russomanno", "habitacao", _P, 3, "Criar programa de moradia para uso de edifícios no centro como moradia social, para idosos e estudantes universitários.", "05. HABITAÇÃO", tags=("centro",)),

    # 06. CULTURA, ESPORTE E JUVENTUDE
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 2, "Fomentar atividades esportivas e culturais na periferia, criando novos polos e usando unidades da rede CEU.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 2, "Incentivar a dinâmica cultural local com escolas e espaços de cultura orientados pela comunidade.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Criar a Escola de Artes Municipal para crianças da rede pública municipal.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Ampliar as atividades do Museu da Cidade de São Paulo, incentivando a produção artística e espaços culturais no centro.", "06. CULTURA, ESPORTE E JUVENTUDE", tags=("centro",)),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 2, "Ampliar a rede de bibliotecas nas escolas e em equipamentos públicos municipais.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Formar um Centro Livre de Artes Cênicas e um Centro Livre de Música e produção multimídia.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Reorganizar e ampliar a Virada Cultural para toda a cidade, com programação permanente.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 2, "Regularizar a situação dos artistas de rua, revisando a Lei de Incentivo à Cultura no município.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Realizar as Olimpíadas Infanto-juvenis e da Terceira Idade.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Criar a Escola Olímpica Municipal para desenvolvimento de atletas identificados nos Centros Esportivos Olímpicos Regionais.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Criar Centros Esportivos Olímpicos Regionais para formar aptidões esportivas nas crianças da rede pública.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Reorganizar e estimular a Virada Esportiva para toda a cidade, com programação permanente.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 3, "Implantar o programa \"ruas de lazer\" em locais sem equipamentos públicos esportivos.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 2, "Incentivar a prática do skate na cidade.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 2, "Formar parcerias com federações esportivas e sociedade civil para desenvolvimento do esporte, inclusive radicais.", "06. CULTURA, ESPORTE E JUVENTUDE"),
    ContentUnit("russomanno", "cultura_esporte_juventude", _P, 2, "Ampliar as ações municipais com a juventude para prevenção, educação e conscientização.", "06. CULTURA, ESPORTE E JUVENTUDE"),

    # 07. DESENVOLVIMENTO ECONÔMICO E EMPREGO
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Criar roteiros turísticos de caráter histórico, religioso, esportivo e gastronômico.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Criar roteiros turísticos de compras, capacitando profissionais especializados em receptivo local.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Multiplicar os centros de informação turística e unificar informações sobre atividades na cidade.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Acelerar a revitalização do centro da cidade com ênfase no adensamento populacional através de moradias.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO", tags=("centro",)),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Incentivar a revitalização urbana dos bairros, criando Arranjos Produtivos Locais (APLs) e cooperativas.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Criar o Centro de Empreendedorismo da Cidade de São Paulo.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Implantar uma rede de incubadoras com apoio de universidades e centros de pesquisa em inovação e tecnologia.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 2, "Criar comitês de indústria, comércio e de serviços para adequar ações públicas às cadeias produtivas.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Criar a \"Incubadora da Esperança\", para dependentes químicos e pós-acidentados.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 2, "Ampliar ações para incentivar a colocação do deficiente no mercado de trabalho.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 2, "Oferecer capacitação e orientação a pessoas de baixa renda para acesso a vagas no serviço público municipal.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),
    ContentUnit("russomanno", "desenvolvimento_economico", _P, 3, "Implantar rede de internet sem fio em toda a cidade, partindo da periferia para o centro.", "07. DESENVOLVIMENTO ECONÔMICO E EMPREGO"),

    # 08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL
    ContentUnit("russomanno", "gestao_estrategia_municipal", _P, 3, "Implantar o Programa Administração Inteligente em todas as áreas da administração, com indicadores próprios de eficiência.", "08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL", tags=("informatizacao",)),
    ContentUnit("russomanno", "gestao_estrategia_municipal", _P, 3, "Criar o Centro de Controle e Ação Municipal, integrando Defesa Civil, GCM, SPTrans, CET, secretarias, PM, PC, Bombeiros, Comgás, Sabesp e Eletropaulo.", "08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL"),
    ContentUnit("russomanno", "gestao_estrategia_municipal", _P, 3, "Criar equipes mistas de emergência em todas as subprefeituras.", "08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL", tags=("subprefeituras",)),
    ContentUnit("russomanno", "gestao_estrategia_municipal", _P, 2, "Criar o Conselho Gestor de Programas e Projetos, com representantes de diversas secretarias.", "08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL"),
    ContentUnit("russomanno", "gestao_estrategia_municipal", _P, 2, "Ampliar e aprimorar os serviços das redes de albergues e abrigos para moradores de rua.", "08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL"),
    ContentUnit("russomanno", "gestao_estrategia_municipal", _P, 2, "Desenvolver programa social com famílias para criar emprego e renda para moradores de rua e albergados.", "08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL"),
    ContentUnit("russomanno", "gestao_estrategia_municipal", _P, 2, "Revalorizar a formação técnica do funcionário público municipal e sua qualificação profissional e salarial.", "08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL", tags=("funcionalismo",)),
    ContentUnit("russomanno", "gestao_estrategia_municipal", _P, 3, "Criar a Brigada de Voluntários Civis.", "08. ESTRATÉGIA MUNICIPAL E ATITUDE SOCIAL"),

    # 09. SEGURANÇA
    ContentUnit("russomanno", "seguranca", _P, 3, "Implantar o Centro de Controle e Ação Municipal com cobertura informatizada para dar suporte à segurança.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 3, "Recuperar e ampliar as bases comunitárias de segurança da GCM.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 2, "Capacitar, qualificar e valorizar a guarda civil metropolitana através de um plano de carreira.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 3, "Implementar as Inspetorias Distritais para aproximar o comando da GCM da população local.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 3, "Ampliar o efetivo da GCM e aparelhar seus recursos profissionais básicos.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 3, "Ampliar o monitoramento por câmeras em áreas de elevada concentração de pessoas.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 2, "Priorizar a segurança nas escolas públicas e no perímetro de seu quadrilátero.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 3, "Implementar iluminação em locais de grande concentração pública e comunidades com grande incidência de crimes.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 2, "Ampliar políticas sociais para moradores em situação de rua, oferecendo condições de dignidade.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 2, "Combater o trabalho infantil e outras práticas de exploração infantil.", "09. SEGURANÇA"),
    ContentUnit("russomanno", "seguranca", _P, 2, "Ampliar os convênios entre o município e as autoridades de segurança do estado.", "09. SEGURANÇA"),

    # 10. RESPEITO AO CIDADÃO
    ContentUnit("russomanno", "cidadania_atendimento", _P, 3, "Criar e implantar o Código de Defesa de Posturas do Consumidor Municipal.", "10. RESPEITO AO CIDADÃO"),
    ContentUnit("russomanno", "cidadania_atendimento", _P, 3, "Criar a Secretaria Especial de Defesa do Consumidor.", "10. RESPEITO AO CIDADÃO"),
    ContentUnit("russomanno", "cidadania_atendimento", _P, 3, "Criar o Procon Municipal.", "10. RESPEITO AO CIDADÃO"),
    ContentUnit("russomanno", "cidadania_atendimento", _P, 3, "Criar um portal de serviços públicos com informação detalhada e interação sobre a postura municipal.", "10. RESPEITO AO CIDADÃO"),
    ContentUnit("russomanno", "cidadania_atendimento", _P, 2, "Adotar índices estatísticos de ação pública para os serviços prestados à população.", "10. RESPEITO AO CIDADÃO"),
]

CHALITA_UNITS: list[ContentUnit] = [
    # Princípios do Governo Chalita
    ContentUnit("chalita", "governanca_geral", "principle", 1, "Governo da Verdade — porque só a transparência vai garantir uma atuação eficiente.", "Princípios do Governo Chalita"),
    ContentUnit("chalita", "governanca_geral", "principle", 1, "Governo do Acolhimento — porque todos têm direito à cidadania e à felicidade.", "Princípios do Governo Chalita"),
    ContentUnit("chalita", "governanca_geral", "principle", 1, "Governo da Coragem — porque é preciso determinação e firmeza para mudar hábitos e processos.", "Princípios do Governo Chalita"),
    ContentUnit("chalita", "governanca_geral", "principle", 1, "Governo da Descentralização — porque a vida acontece no território.", "Princípios do Governo Chalita"),
    ContentUnit("chalita", "governanca_geral", "principle", 1, "Governo da Diversidade — porque assim é a alma de São Paulo.", "Princípios do Governo Chalita"),
    ContentUnit("chalita", "governanca_geral", "principle", 1, "Governo da Competência — porque um futuro melhor se faz com o conhecimento e o aproveitamento do potencial humano.", "Princípios do Governo Chalita"),

    # Objetivos do Governo Chalita
    ContentUnit("chalita", "governanca_geral", "objective", 2, "Construir a São Paulo do Século XXI.", "Objetivos do Governo Chalita"),
    ContentUnit("chalita", "governanca_geral", "objective", 2, "Enfrentar as desigualdades socioespaciais.", "Objetivos do Governo Chalita"),
    ContentUnit("chalita", "governanca_geral", "objective", 2, "Realizar uma gestão territorial, com ações setoriais.", "Objetivos do Governo Chalita"),
    ContentUnit("chalita", "governanca_geral", "objective", 2, "Dar maior eficiência à administração pública municipal.", "Objetivos do Governo Chalita"),

    # Diretrizes de Governo
    ContentUnit("chalita", "governanca_geral", "directive", 2, "Manter planos e projetos que bem atendam às necessidades da população, independentemente dos governos que os criaram.", "Diretrizes de Governo"),
    ContentUnit("chalita", "governanca_geral", "directive", 2, "Racionalizar e moralizar os gastos públicos.", "Diretrizes de Governo"),
    ContentUnit("chalita", "gestao_estrategia_municipal", "directive", 2, "Valorizar o funcionalismo, em todas as dimensões e atividades do Governo.", "Diretrizes de Governo", tags=("funcionalismo",)),
    ContentUnit("chalita", "governanca_geral", "directive", 2, "Priorizar investimentos em políticas sociais.", "Diretrizes de Governo"),
    ContentUnit("chalita", "gestao_estrategia_municipal", "directive", 2, "Promover a descentralização, a desconcentração e a participação democrática na gestão e na administração municipal.", "Diretrizes de Governo", tags=("descentralizacao",)),
    ContentUnit("chalita", "gestao_estrategia_municipal", "directive", 3, "Regionalizar o processo de construção do orçamento municipal.", "Diretrizes de Governo"),
    ContentUnit("chalita", "gestao_estrategia_municipal", "directive", 3, "Montar um sistema descentralizado de gestão regional e ação nos lugares, consolidando o papel das subprefeituras.", "Diretrizes de Governo", tags=("descentralizacao", "subprefeituras")),
    ContentUnit("chalita", "governanca_geral", "directive", 2, "Garantir a articulação com outros níveis de governo — estadual, federal e outros municípios da Região Metropolitana.", "Diretrizes de Governo"),
    ContentUnit("chalita", "habitacao", "directive", 3, "Reavaliar e atualizar o Plano Diretor de São Paulo.", "Diretrizes de Governo"),
    ContentUnit("chalita", "governanca_geral", "directive", 2, "Conceber um sistema de monitoramento e análises do território paulistano.", "Diretrizes de Governo"),
    ContentUnit("chalita", "gestao_estrategia_municipal", "directive", 2, "Modernizar, informatizar e interligar a gestão pública municipal, garantindo transparência e fiscalização.", "Diretrizes de Governo", tags=("informatizacao",)),
    ContentUnit("chalita", "desenvolvimento_economico", "directive", 3, "Restaurar e revalorizar o centro da cidade de São Paulo, com justiça socioespacial.", "Diretrizes de Governo", tags=("centro",)),
    ContentUnit("chalita", "cidadania_atendimento", "directive", 3, "Prestar contas do cumprimento das metas previstas na Emenda n. 30 da Lei Orgânica do Município, perante a sociedade civil e a Rede Nossa São Paulo.", "Diretrizes de Governo"),
    ContentUnit("chalita", "governanca_geral", "directive", 2, "Adequar a cidade ao papel de metrópole global, corporativa, fragmentada, informacional e transacional.", "Diretrizes de Governo"),
]

ALL_UNITS: list[ContentUnit] = RUSSOMANNO_UNITS + CHALITA_UNITS
