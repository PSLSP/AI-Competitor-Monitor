"""
Pydantic схемы для API
"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


# === Запросы ===

class TextAnalysisRequest(BaseModel):
    """Запрос на анализ текста"""
    text: str = Field(..., min_length=10, description="Текст для анализа")


class ParseDemoRequest(BaseModel):
    """Запрос на парсинг URL"""
    url: str = Field(..., description="URL для парсинга")


# === Вложенные модели ===

class AnimationPotential(BaseModel):
    """Потенциал анимации"""
    score: int = Field(0, ge=0, le=10, description="Оценка потенциала анимации (0-10)")
    recommended_elements: List[str] = Field(default_factory=list, description="Рекомендуемые элементы для анимации")


# === Ответы ===

class CompetitorAnalysis(BaseModel):
    """Структурированный анализ конкурента"""
    strengths: List[str] = Field(default_factory=list, description="Сильные стороны")
    weaknesses: List[str] = Field(default_factory=list, description="Слабые стороны")
    unique_offers: List[str] = Field(default_factory=list, description="Уникальные предложения")
    recommendations: List[str] = Field(default_factory=list, description="Рекомендации")
    summary: str = Field("", description="Общее резюме")
    
    # Новые поля
    design_score: Optional[int] = Field(None, ge=0, le=10, description="Оценка дизайна (0-10)")
    trust_level: Optional[int] = Field(None, ge=0, le=10, description="Уровень доверия (0-10)")
    ai_maturity_perception: Optional[int] = Field(None, ge=0, le=10, description="Восприятие зрелости AI (0-10)")
    value_proposition_clarity: Optional[int] = Field(None, ge=0, le=10, description="Ясность ценностного предложения (0-10)")
    enterprise_readiness_score: Optional[int] = Field(None, ge=0, le=10, description="Готовность к enterprise (0-10)")
    ai_washing_risk: Optional[int] = Field(None, ge=0, le=10, description="Риск AI washing (0-10)")
    automation_focus_areas: List[str] = Field(default_factory=list, description="Области фокуса автоматизации")
    decision_maker_targeting: List[str] = Field(default_factory=list, description="Целевые лица, принимающие решения")
    animation_potential: Optional[AnimationPotential] = Field(None, description="Потенциал анимации")


class ImageAnalysis(BaseModel):
    """Анализ изображения"""
    description: str = Field("", description="Описание изображения")
    marketing_insights: List[str] = Field(default_factory=list, description="Маркетинговые инсайты")
    visual_style_score: int = Field(0, ge=0, le=10, description="Оценка визуального стиля (0-10)")
    visual_style_analysis: str = Field("", description="Анализ визуального стиля")
    recommendations: List[str] = Field(default_factory=list, description="Рекомендации")
    
    # Новые поля
    design_score: Optional[int] = Field(None, ge=0, le=10, description="Оценка дизайна (0-10)")
    trust_level: Optional[int] = Field(None, ge=0, le=10, description="Уровень доверия (0-10)")
    ai_maturity_perception: Optional[int] = Field(None, ge=0, le=10, description="Восприятие зрелости AI (0-10)")
    value_proposition_clarity: Optional[int] = Field(None, ge=0, le=10, description="Ясность ценностного предложения (0-10)")
    enterprise_readiness_score: Optional[int] = Field(None, ge=0, le=10, description="Готовность к enterprise (0-10)")
    ai_washing_risk: Optional[int] = Field(None, ge=0, le=10, description="Риск AI washing (0-10)")
    automation_focus_areas: List[str] = Field(default_factory=list, description="Области фокуса автоматизации")
    decision_maker_targeting: List[str] = Field(default_factory=list, description="Целевые лица, принимающие решения")
    animation_potential: Optional[AnimationPotential] = Field(None, description="Потенциал анимации")


class ParsedContent(BaseModel):
    """Результат парсинга страницы"""
    url: str
    title: Optional[str] = None
    h1: Optional[str] = None
    first_paragraph: Optional[str] = None
    analysis: Optional[CompetitorAnalysis] = None
    error: Optional[str] = None


class TextAnalysisResponse(BaseModel):
    """Ответ на анализ текста"""
    success: bool
    analysis: Optional[CompetitorAnalysis] = None
    error: Optional[str] = None


class ImageAnalysisResponse(BaseModel):
    """Ответ на анализ изображения"""
    success: bool
    analysis: Optional[ImageAnalysis] = None
    error: Optional[str] = None


class ParseDemoResponse(BaseModel):
    """Ответ на парсинг"""
    success: bool
    data: Optional[ParsedContent] = None
    error: Optional[str] = None


# === История ===

class HistoryItem(BaseModel):
    """Элемент истории"""
    id: str
    timestamp: datetime
    request_type: str  # "text", "image", "parse"
    request_summary: str
    response_summary: str
    # Полные данные для просмотра
    full_analysis: Optional[CompetitorAnalysis] = None
    full_image_analysis: Optional[ImageAnalysis] = None
    full_parsed_content: Optional[ParsedContent] = None


class HistoryResponse(BaseModel):
    """Ответ со списком истории"""
    items: List[HistoryItem]
    total: int

