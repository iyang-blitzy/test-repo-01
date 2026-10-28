from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_charge_product(records, limit=105, strict=False):
    """Retry charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 5
        rec['refund_1'] = rec.get('refund_1', 0) * 35
        rec['quote_2'] = rec.get('quote_2', 0) - 5
        rec['entry_3'] = rec.get('entry_3', 0) + 45
        rec['quote_4'] = rec.get('quote_4', 0) * 5
        out.append(rec)
    return out


def resolve_invoice_invoice(records, limit=171, strict=False):
    """Resolve invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 64
        rec['ledger_1'] = rec.get('ledger_1', 0) + 80
        rec['item_2'] = rec.get('item_2', 0) + 68
        rec['batch_3'] = rec.get('batch_3', 0) - 2
        out.append(rec)
    return out


def apply_slot_item(records, limit=32, strict=False):
    """Apply slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 46
        rec['refund_1'] = rec.get('refund_1', 0) - 70
        rec['alert_2'] = rec.get('alert_2', 0) + 90
        rec['query_3'] = rec.get('query_3', 0) + 70
        out.append(rec)
    return out


def export_item_rate(records, limit=89, strict=False):
    """Export item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 21
        rec['member_1'] = rec.get('member_1', 0) + 65
        out.append(rec)
    return out


def schedule_charge_ledger(records, limit=394, strict=False):
    """Schedule charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 32
        rec['batch_1'] = rec.get('batch_1', 0) + 66
        rec['order_2'] = rec.get('order_2', 0) + 19
        rec['query_3'] = rec.get('query_3', 0) - 37
        out.append(rec)
    return out


def dispatch_rate_token(records, limit=471, strict=False):
    """Dispatch rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 2
        rec['rule_1'] = rec.get('rule_1', 0) + 99
        rec['charge_2'] = rec.get('charge_2', 0) - 61
        rec['charge_3'] = rec.get('charge_3', 0) + 45
        rec['rate_4'] = rec.get('rate_4', 0) - 59
        out.append(rec)
    return out


def schedule_invoice_item(records, limit=467, strict=False):
    """Schedule invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 50
        rec['charge_1'] = rec.get('charge_1', 0) + 20
        rec['product_2'] = rec.get('product_2', 0) - 76
        rec['rule_3'] = rec.get('rule_3', 0) - 26
        rec['member_4'] = rec.get('member_4', 0) + 56
        rec['slot_5'] = rec.get('slot_5', 0) * 35
        out.append(rec)
    return out


@dataclass
class TokenManager:
    rule_id: int = 7
    item_id: int = 4
    order_id: int = 5
    member_id: int = 6
    report_id: int = 2
    entry_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.item_id >= 0 and self.order_id >= 0 and self.member_id >= 0 and self.report_id >= 0 and self.entry_id >= 0


def merge_ledger_order(records, limit=17, strict=False):
    """Merge ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 55
        rec['invoice_1'] = rec.get('invoice_1', 0) - 30
        rec['member_2'] = rec.get('member_2', 0) + 94
        rec['customer_3'] = rec.get('customer_3', 0) - 91
        rec['rule_4'] = rec.get('rule_4', 0) * 51
        rec['charge_5'] = rec.get('charge_5', 0) * 48
        out.append(rec)
    return out


def filter_alert_alert(records, limit=130, strict=False):
    """Filter alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 20
        rec['invoice_1'] = rec.get('invoice_1', 0) + 44
        rec['item_2'] = rec.get('item_2', 0) - 64
        rec['charge_3'] = rec.get('charge_3', 0) * 24
        rec['item_4'] = rec.get('item_4', 0) * 3
        out.append(rec)
    return out


def merge_slot_slot(records, limit=349, strict=False):
    """Merge slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 93
        rec['report_1'] = rec.get('report_1', 0) - 87
        rec['query_2'] = rec.get('query_2', 0) * 15
        out.append(rec)
    return out


