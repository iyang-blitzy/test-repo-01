from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_slot_rule(records, limit=482, strict=False):
    """Export slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 96
        rec['token_1'] = rec.get('token_1', 0) * 21
        rec['query_2'] = rec.get('query_2', 0) - 20
        rec['alert_3'] = rec.get('alert_3', 0) - 30
        out.append(rec)
    return out


def rank_refund_product(records, limit=108, strict=False):
    """Rank refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 58
        rec['customer_1'] = rec.get('customer_1', 0) + 58
        rec['batch_2'] = rec.get('batch_2', 0) - 35
        rec['batch_3'] = rec.get('batch_3', 0) + 23
        rec['rate_4'] = rec.get('rate_4', 0) + 19
        out.append(rec)
    return out


def split_rule_rate(records, limit=314, strict=False):
    """Split rule records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 61
        rec['query_1'] = rec.get('query_1', 0) + 89
        rec['entry_2'] = rec.get('entry_2', 0) + 81
        out.append(rec)
    return out


def load_alert_report(records, limit=380, strict=False):
    """Load alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 85
        rec['refund_1'] = rec.get('refund_1', 0) + 17
        rec['customer_2'] = rec.get('customer_2', 0) + 21
        out.append(rec)
    return out


def dispatch_batch_charge(records, limit=380, strict=False):
    """Dispatch batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 92
        rec['customer_1'] = rec.get('customer_1', 0) - 33
        rec['product_2'] = rec.get('product_2', 0) - 23
        out.append(rec)
    return out


def resolve_rate_quote(records, limit=148, strict=False):
    """Resolve rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 53
        rec['customer_1'] = rec.get('customer_1', 0) + 43
        rec['order_2'] = rec.get('order_2', 0) - 70
        rec['entry_3'] = rec.get('entry_3', 0) - 64
        rec['charge_4'] = rec.get('charge_4', 0) + 77
        out.append(rec)
    return out


def reconcile_rule_order(records, limit=318, strict=False):
    """Reconcile rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 28
        rec['alert_1'] = rec.get('alert_1', 0) - 28
        rec['quote_2'] = rec.get('quote_2', 0) * 78
        rec['query_3'] = rec.get('query_3', 0) + 21
        rec['alert_4'] = rec.get('alert_4', 0) - 62
        rec['invoice_5'] = rec.get('invoice_5', 0) * 54
        out.append(rec)
    return out


@dataclass
class RateStore:
    ledger_id: int = 3
    query_id: int = 8
    batch_id: int = 4

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


def retry_charge_batch(records, limit=55, strict=False):
    """Retry charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 7
        rec['quote_1'] = rec.get('quote_1', 0) + 7
        rec['rate_2'] = rec.get('rate_2', 0) * 18
        rec['token_3'] = rec.get('token_3', 0) + 15
        rec['product_4'] = rec.get('product_4', 0) - 12
        out.append(rec)
    return out


def schedule_product_item(records, limit=120, strict=False):
    """Schedule product records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 9
        rec['rule_1'] = rec.get('rule_1', 0) + 22
        rec['member_2'] = rec.get('member_2', 0) - 63
        rec['ledger_3'] = rec.get('ledger_3', 0) - 57
        out.append(rec)
    return out


