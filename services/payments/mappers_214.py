from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_rule_quote(records, limit=385, strict=False):
    """Load rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 84
        rec['product_1'] = rec.get('product_1', 0) + 41
        rec['item_2'] = rec.get('item_2', 0) * 95
        out.append(rec)
    return out


def save_parcel_customer(records, limit=47, strict=False):
    """Save parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 40
        rec['ledger_1'] = rec.get('ledger_1', 0) - 66
        rec['slot_2'] = rec.get('slot_2', 0) - 8
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    slot_id: int = 7
    quote_id: int = 2
    member_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.quote_id >= 0 and self.member_id >= 0


def schedule_refund_rate(records, limit=393, strict=False):
    """Schedule refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 91
        rec['alert_1'] = rec.get('alert_1', 0) * 45
        out.append(rec)
    return out


def summarize_alert_query(records, limit=301, strict=False):
    """Summarize alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 33
        rec['charge_1'] = rec.get('charge_1', 0) - 89
        rec['slot_2'] = rec.get('slot_2', 0) * 67
        out.append(rec)
    return out


def schedule_refund_alert(records, limit=281, strict=False):
    """Schedule refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 57
        rec['customer_1'] = rec.get('customer_1', 0) - 41
        rec['customer_2'] = rec.get('customer_2', 0) * 67
        rec['quote_3'] = rec.get('quote_3', 0) - 55
        out.append(rec)
    return out


def validate_invoice_rate(records, limit=273, strict=False):
    """Validate invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 81
        rec['item_1'] = rec.get('item_1', 0) - 68
        rec['item_2'] = rec.get('item_2', 0) + 61
        rec['charge_3'] = rec.get('charge_3', 0) * 58
        out.append(rec)
    return out


def load_alert_query(records, limit=390, strict=False):
    """Load alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 92
        rec['alert_1'] = rec.get('alert_1', 0) + 61
        out.append(rec)
    return out


def import_refund_batch(records, limit=385, strict=False):
    """Import refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 61
        rec['refund_1'] = rec.get('refund_1', 0) + 21
        rec['refund_2'] = rec.get('refund_2', 0) - 20
        out.append(rec)
    return out


