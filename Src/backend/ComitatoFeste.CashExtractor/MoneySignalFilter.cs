using System.Text.RegularExpressions;

namespace ComitatoFeste.CashExtractor;

/// <summary>
/// Pre-filtro economico (nessuna chiamata a un modello) per decidere se il testo di un punto
/// vale la pena di essere mandato all'estrazione: la storia conta ormai centinaia di punti, la
/// stragrande maggioranza senza alcun riferimento a soldi. Pensato per non avere falsi negativi
/// (meglio mandare qualche punto in più al modello, che scopre da solo che non c'è nulla da
/// estrarre, che perdere una cifra vera).
/// </summary>
public static partial class MoneySignalFilter
{
    // Simbolo/valuta espliciti, o una cifra con decimali (quasi sempre un importo quando compare
    // vicino a "euro"/"€"), o una delle parole chiave del lessico "soldi" del comitato.
    [GeneratedRegex(@"€|\beur\b|\beuro\b|\d+[.,]\d{2}\b", RegexOptions.IgnoreCase)]
    private static partial Regex MoneyPattern();

    [GeneratedRegex(
        @"\b(cass\w*|budget|preventiv\w*|bilanci\w*|rendicont\w*|spes\w*|spend\w*|cost\w*|" +
        @"pag\w*|incass\w*|entrat\w*|uscit\w*|sold\w*|quot\w*|contribut\w*|raccolt\w*|" +
        @"donazion\w*|sponsor\w*|fattur\w*|scontrin\w*|ricevut\w*|offert\w*|sald\w*|debit\w*|credit\w*)\b",
        RegexOptions.IgnoreCase)]
    private static partial Regex KeywordPattern();

    /// <summary>Vero se il testo contiene un possibile riferimento a una cifra di denaro.</summary>
    public static bool MayMentionMoney(string text) =>
        !string.IsNullOrWhiteSpace(text) && (MoneyPattern().IsMatch(text) || (KeywordPattern().IsMatch(text) && ContainsDigits(text)));

    private static bool ContainsDigits(string text)
    {
        foreach (var c in text)
            if (char.IsDigit(c))
                return true;
        return false;
    }
}
