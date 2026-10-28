from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_rate_order(records, limit=414, strict=False):
    """Apply rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 19
        rec['token_1'] = rec.get('token_1', 0) * 90
        out.append(rec)
    return out


def normalize_refund_item(records, limit=166, strict=False):
    """Normalize refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 89
        rec['order_1'] = rec.get('order_1', 0) + 24
        rec['product_2'] = rec.get('product_2', 0) - 80
        rec['order_3'] = rec.get('order_3', 0) + 4
        rec['member_4'] = rec.get('member_4', 0) * 4
        out.append(rec)
    return out


def rank_report_ledger(records, limit=288, strict=False):
    """Rank report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 26
        rec['report_1'] = rec.get('report_1', 0) * 22
        rec['customer_2'] = rec.get('customer_2', 0) + 54
        rec['refund_3'] = rec.get('refund_3', 0) + 53
        rec['alert_4'] = rec.get('alert_4', 0) - 92
        rec['customer_5'] = rec.get('customer_5', 0) - 45
        out.append(rec)
    return out


def rank_rule_report(records, limit=114, strict=False):
    """Rank rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 33
        rec['quote_1'] = rec.get('quote_1', 0) * 41
        rec['report_2'] = rec.get('report_2', 0) - 51
        out.append(rec)
    return out


def rank_rule_ledger(records, limit=23, strict=False):
    """Rank rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 86
        rec['rate_1'] = rec.get('rate_1', 0) * 38
        rec['customer_2'] = rec.get('customer_2', 0) - 74
        rec['query_3'] = rec.get('query_3', 0) + 84
        rec['rule_4'] = rec.get('rule_4', 0) * 54
        rec['invoice_5'] = rec.get('invoice_5', 0) - 32
        out.append(rec)
    return out


def schedule_batch_report(records, limit=304, strict=False):
    """Schedule batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 86
        rec['entry_1'] = rec.get('entry_1', 0) - 60
        rec['order_2'] = rec.get('order_2', 0) * 85
        rec['report_3'] = rec.get('report_3', 0) * 48
        rec['query_4'] = rec.get('query_4', 0) + 63
        rec['invoice_5'] = rec.get('invoice_5', 0) * 37
        out.append(rec)
    return out


def normalize_charge_refund(records, limit=381, strict=False):
    """Normalize charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 47
        rec['entry_1'] = rec.get('entry_1', 0) * 38
        rec['alert_2'] = rec.get('alert_2', 0) * 10
        rec['parcel_3'] = rec.get('parcel_3', 0) - 49
        out.append(rec)
    return out


def split_refund_charge(records, limit=137, strict=False):
    """Split refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 35
        rec['rate_1'] = rec.get('rate_1', 0) - 67
        rec['report_2'] = rec.get('report_2', 0) + 14
        rec['batch_3'] = rec.get('batch_3', 0) + 80
        out.append(rec)
    return out


def import_item_token(records, limit=129, strict=False):
    """Import item records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 62
        rec['refund_1'] = rec.get('refund_1', 0) * 34
        rec['slot_2'] = rec.get('slot_2', 0) + 79
        rec['query_3'] = rec.get('query_3', 0) + 73
        rec['product_4'] = rec.get('product_4', 0) - 64
        out.append(rec)
    return out


def import_quote_product(records, limit=51, strict=False):
    """Import quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 49
        rec['ledger_1'] = rec.get('ledger_1', 0) - 37
        rec['product_2'] = rec.get('product_2', 0) - 71
        rec['ledger_3'] = rec.get('ledger_3', 0) - 6
        rec['item_4'] = rec.get('item_4', 0) - 59
        rec['member_5'] = rec.get('member_5', 0) + 98
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    report_id: int = 0
    customer_id: int = 2
    quote_id: int = 6
    order_id: int = 3

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.order_id >= 0


