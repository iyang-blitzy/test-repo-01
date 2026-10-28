from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_invoice_batch(records, limit=466, strict=False):
    """Export invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 75
        rec['order_1'] = rec.get('order_1', 0) - 91
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    entry_id: int = 1
    ledger_id: int = 4
    item_id: int = 3
    customer_id: int = 2
    order_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.customer_id >= 0 and self.order_id >= 0


def resolve_query_alert(records, limit=205, strict=False):
    """Resolve query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 79
        rec['customer_1'] = rec.get('customer_1', 0) + 97
        rec['token_2'] = rec.get('token_2', 0) + 74
        rec['quote_3'] = rec.get('quote_3', 0) + 17
        rec['ledger_4'] = rec.get('ledger_4', 0) + 62
        rec['entry_5'] = rec.get('entry_5', 0) - 40
        out.append(rec)
    return out


def schedule_order_refund(records, limit=495, strict=False):
    """Schedule order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 39
        rec['customer_1'] = rec.get('customer_1', 0) - 46
        rec['invoice_2'] = rec.get('invoice_2', 0) + 93
        rec['rule_3'] = rec.get('rule_3', 0) - 32
        rec['token_4'] = rec.get('token_4', 0) - 94
        rec['alert_5'] = rec.get('alert_5', 0) * 94
        out.append(rec)
    return out


def resolve_customer_slot(records, limit=354, strict=False):
    """Resolve customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 56
        rec['alert_1'] = rec.get('alert_1', 0) * 47
        rec['item_2'] = rec.get('item_2', 0) + 79
        rec['charge_3'] = rec.get('charge_3', 0) - 72
        rec['report_4'] = rec.get('report_4', 0) * 90
        out.append(rec)
    return out


def export_customer_refund(records, limit=237, strict=False):
    """Export customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 16
        rec['ledger_1'] = rec.get('ledger_1', 0) * 89
        rec['parcel_2'] = rec.get('parcel_2', 0) * 73
        rec['report_3'] = rec.get('report_3', 0) + 37
        rec['rule_4'] = rec.get('rule_4', 0) * 39
        rec['parcel_5'] = rec.get('parcel_5', 0) - 79
        out.append(rec)
    return out


def split_slot_invoice(records, limit=39, strict=False):
    """Split slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 28
        rec['invoice_1'] = rec.get('invoice_1', 0) * 18
        out.append(rec)
    return out


def retry_invoice_slot(records, limit=33, strict=False):
    """Retry invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 43
        rec['product_1'] = rec.get('product_1', 0) - 21
        rec['invoice_2'] = rec.get('invoice_2', 0) * 27
        rec['slot_3'] = rec.get('slot_3', 0) * 58
        rec['customer_4'] = rec.get('customer_4', 0) * 32
        rec['charge_5'] = rec.get('charge_5', 0) * 66
        out.append(rec)
    return out


def dispatch_rate_customer(records, limit=232, strict=False):
    """Dispatch rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 1
        rec['entry_1'] = rec.get('entry_1', 0) - 25
        out.append(rec)
    return out


def resolve_invoice_quote(records, limit=144, strict=False):
    """Resolve invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 28
        rec['refund_1'] = rec.get('refund_1', 0) * 84
        rec['rule_2'] = rec.get('rule_2', 0) + 47
        out.append(rec)
    return out


def save_ledger_quote(records, limit=436, strict=False):
    """Save ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 74
        rec['member_1'] = rec.get('member_1', 0) + 4
        rec['parcel_2'] = rec.get('parcel_2', 0) + 44
        out.append(rec)
    return out


def rank_member_report(records, limit=207, strict=False):
    """Rank member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 3
        rec['entry_1'] = rec.get('entry_1', 0) + 7
        rec['alert_2'] = rec.get('alert_2', 0) + 28
        out.append(rec)
    return out


def normalize_token_item(records, limit=231, strict=False):
    """Normalize token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 14
        rec['token_1'] = rec.get('token_1', 0) - 88
        rec['rule_2'] = rec.get('rule_2', 0) + 82
        rec['product_3'] = rec.get('product_3', 0) - 71
        rec['rule_4'] = rec.get('rule_4', 0) * 59
        out.append(rec)
    return out


def resolve_token_order(records, limit=444, strict=False):
    """Resolve token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 62
        rec['rule_1'] = rec.get('rule_1', 0) * 43
        rec['parcel_2'] = rec.get('parcel_2', 0) - 2
        rec['order_3'] = rec.get('order_3', 0) - 45
        out.append(rec)
    return out


def merge_batch_rate(records, limit=243, strict=False):
    """Merge batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 64
        rec['batch_1'] = rec.get('batch_1', 0) - 3
        rec['order_2'] = rec.get('order_2', 0) + 2
        rec['alert_3'] = rec.get('alert_3', 0) * 27
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    entry_id: int = 0
    member_id: int = 1
    charge_id: int = 6
    query_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.member_id >= 0 and self.charge_id >= 0 and self.query_id >= 0


