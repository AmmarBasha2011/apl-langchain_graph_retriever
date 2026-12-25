"""مولّد تلقائياً — مكتبة langchain_graph_retriever لـ APL.

مكتبة langchain_graph_retriever للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_graph_retriever، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_GRAPH_RETRIEVER_FUNCS = {
    "مكتبة_ادابتيرس_لانجتشين_شريديد_لانجتشين_ادابتير": "langchain_graph_retriever.adapters.langchain.ShreddedLangchainAdapter",
    "مكتبة_ادابتيرس_لانجتشين_شريديد_لانجتشين_ادابتير_حدّث_صفّي_هوك": "langchain_graph_retriever.adapters.langchain.ShreddedLangchainAdapter.update_filter_hook",
    "مكتبة_ادابتيرس_لانجتشين_شريديد_لانجتشين_ادابتير_فورمات_دوكومينتس_هوك": "langchain_graph_retriever.adapters.langchain.ShreddedLangchainAdapter.format_documents_hook",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير": "langchain_graph_retriever.adapters.langchain.LangchainAdapter",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_اجيت": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.aget",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_اسيرتش": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.asearch",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_اسيرتش_ويث_يمبيدينج": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.asearch_with_embedding",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_ايمبيد_كويري": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.aembed_query",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_جلب": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.get",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_حدّث_صفّي_هوك": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.update_filter_hook",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_سيرتش": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.search",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_سيرتش_ويث_يمبيدينج": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.search_with_embedding",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_فورمات_دوكومينتس_هوك": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.format_documents_hook",
    "مكتبة_ادابتيرس_لانجتشين_لانجتشين_ادابتير_يمبيد_كويري": "langchain_graph_retriever.adapters.langchain.LangchainAdapter.embed_query",
    "مكتبة_ادابتيرس_ين_ميموري_ين_ميموري_ادابتير": "langchain_graph_retriever.adapters.in_memory.InMemoryAdapter",
    "مكتبة_ادابتيرس_ينفيرينك_ينفير_ادابتير": "langchain_graph_retriever.adapters.inference.infer_adapter",
    "مكتبة_ترانسفورميرس_بارينت_بارينت_ترانسفورمير": "langchain_graph_retriever.transformers.parent.ParentTransformer",
    "مكتبة_ترانسفورميرس_بارينت_بارينت_ترانسفورمير_ترانسفورم_دوكومينتس": "langchain_graph_retriever.transformers.parent.ParentTransformer.transform_documents",
    "مكتبة_ترانسفورميرس_شريدينج_شريدينج_ترانسفورمير": "langchain_graph_retriever.transformers.shredding.ShreddingTransformer",
    "مكتبة_ترانسفورميرس_شريدينج_شريدينج_ترانسفورمير_ترانسفورم_دوكومينتس": "langchain_graph_retriever.transformers.shredding.ShreddingTransformer.transform_documents",
    "مكتبة_ترانسفورميرس_شريدينج_شريدينج_ترانسفورمير_ريستور_دوكومينتس": "langchain_graph_retriever.transformers.shredding.ShreddingTransformer.restore_documents",
    "مكتبة_ترانسفورميرس_شريدينج_شريدينج_ترانسفورمير_شريديد_قيمة": "langchain_graph_retriever.transformers.shredding.ShreddingTransformer.shredded_value",
    "مكتبة_ترانسفورميرس_شريدينج_شريدينج_ترانسفورمير_شريديد_مفتاح": "langchain_graph_retriever.transformers.shredding.ShreddingTransformer.shredded_key",
    "مكتبة_ترانسفورميرس_هتمل_هيبيرلينك_ترانسفورمير": "langchain_graph_retriever.transformers.html.HyperlinkTransformer",
    "مكتبة_ترانسفورميرس_هتمل_هيبيرلينك_ترانسفورمير_ترانسفورم_دوكومينتس": "langchain_graph_retriever.transformers.html.HyperlinkTransformer.transform_documents",
    "مكتبة_جراف_ريتريفير_جراف_ريتريفير": "langchain_graph_retriever.graph_retriever.GraphRetriever",
    "مكتبة_جراف_ريتريفير_جراف_ريتريفير_ابلي_يكسترا": "langchain_graph_retriever.graph_retriever.GraphRetriever.apply_extra",
    "مكتبة_جراف_ريتريفير_جراف_ريتريفير_ادابتير": "langchain_graph_retriever.graph_retriever.GraphRetriever.adapter",
    "مكتبة_جراف_ريتريفير_جراف_ريتريفير_موديل_بوست_ينيت": "langchain_graph_retriever.graph_retriever.GraphRetriever.model_post_init",
    "مكتبة_دوكومينت_جراف_إنشاء_جراف": "langchain_graph_retriever.document_graph.create_graph",
    "مكتبة_دوكومينت_جراف_جمّع_حسب_كومونيتي": "langchain_graph_retriever.document_graph.group_by_community",
}

LANGCHAIN_GRAPH_RETRIEVER_CONSTS = {
    "مكتبة_ادابتيرس_ين_ميموري_ميتاداتا_يمبيدينج_KEY": "langchain_graph_retriever.adapters.in_memory.METADATA_EMBEDDING_KEY",
    "مكتبة_ادابتيرس_ينفيرينك_ادابتيرس_PKG": "langchain_graph_retriever.adapters.inference.ADAPTERS_PKG",
    "مكتبة_ترانسفورميرس_شريدينج_افتراضي_PATH_ديليميتير": "langchain_graph_retriever.transformers.shredding.DEFAULT_PATH_DELIMITER",
    "مكتبة_ترانسفورميرس_شريدينج_افتراضي_ستاتيك_VALUE": "langchain_graph_retriever.transformers.shredding.DEFAULT_STATIC_VALUE",
    "مكتبة_ترانسفورميرس_شريدينج_شريديد_KEYS_KEY": "langchain_graph_retriever.transformers.shredding.SHREDDED_KEYS_KEY",
}

IMPORT_MODULES = ['langchain_graph_retriever', 'langchain_graph_retriever.adapters.in_memory', 'langchain_graph_retriever.adapters.inference', 'langchain_graph_retriever.adapters.langchain', 'langchain_graph_retriever.document_graph', 'langchain_graph_retriever.graph_retriever', 'langchain_graph_retriever.transformers.html', 'langchain_graph_retriever.transformers.parent', 'langchain_graph_retriever.transformers.shredding']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_graph_retriever)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_GRAPH_RETRIEVER_HELP = [
    "# langchain_graph_retriever - مكتبة langchain_graph_retriever للغة APL",
]

_LANGCHAIN_GRAPH_RETRIEVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_graph_retriever_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_GRAPH_RETRIEVER_CONSTS:
        return LANGCHAIN_GRAPH_RETRIEVER_CONSTS[word]
    if word in LANGCHAIN_GRAPH_RETRIEVER_FUNCS:
        return LANGCHAIN_GRAPH_RETRIEVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_GRAPH_RETRIEVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_GRAPH_RETRIEVER_TOKEN.sub(_langchain_graph_retriever_replace, text)
