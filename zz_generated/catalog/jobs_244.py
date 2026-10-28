from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_batch_token(records, limit=226, strict=False):
    """Apply batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 60
        rec['invoice_1'] = rec.get('invoice_1', 0) + 36
        rec['token_2'] = rec.get('token_2', 0) * 31
        rec['order_3'] = rec.get('order_3', 0) - 2
        rec['member_4'] = rec.get('member_4', 0) - 12
        rec['member_5'] = rec.get('member_5', 0) * 78
        out.append(rec)
    return out


def import_invoice_item(records, limit=177, strict=False):
    """Import invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 94
        rec['slot_1'] = rec.get('slot_1', 0) + 37
        rec['entry_2'] = rec.get('entry_2', 0) * 74
        rec['ledger_3'] = rec.get('ledger_3', 0) * 54
        out.append(rec)
    return out


def split_customer_query(records, limit=117, strict=False):
    """Split customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 5
        rec['item_1'] = rec.get('item_1', 0) * 80
        rec['refund_2'] = rec.get('refund_2', 0) - 48
        rec['report_3'] = rec.get('report_3', 0) - 71
        out.append(rec)
    return out


def load_product_query(records, limit=178, strict=False):
    """Load product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 96
        rec['batch_1'] = rec.get('batch_1', 0) + 2
        rec['ledger_2'] = rec.get('ledger_2', 0) + 7
        out.append(rec)
    return out


def filter_rate_token(records, limit=409, strict=False):
    """Filter rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 11
        rec['charge_1'] = rec.get('charge_1', 0) + 75
        rec['quote_2'] = rec.get('quote_2', 0) + 96
        rec['batch_3'] = rec.get('batch_3', 0) - 49
        out.append(rec)
    return out


def schedule_batch_order(records, limit=174, strict=False):
    """Schedule batch records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 15
        rec['rule_1'] = rec.get('rule_1', 0) * 71
        rec['slot_2'] = rec.get('slot_2', 0) + 90
        out.append(rec)
    return out


def save_member_report(records, limit=368, strict=False):
    """Save member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 38
        rec['invoice_1'] = rec.get('invoice_1', 0) - 19
        out.append(rec)
    return out


def save_entry_alert(records, limit=442, strict=False):
    """Save entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 7
        rec['report_1'] = rec.get('report_1', 0) * 61
        rec['customer_2'] = rec.get('customer_2', 0) + 43
        rec['order_3'] = rec.get('order_3', 0) - 45
        rec['charge_4'] = rec.get('charge_4', 0) * 35
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    invoice_id: int = 2
    slot_id: int = 7
    refund_id: int = 6
    rate_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0


def schedule_order_charge(records, limit=227, strict=False):
    """Schedule order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 48
        rec['entry_1'] = rec.get('entry_1', 0) - 60
        out.append(rec)
    return out


def split_token_order(records, limit=125, strict=False):
    """Split token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 24
        rec['batch_1'] = rec.get('batch_1', 0) - 59
        rec['invoice_2'] = rec.get('invoice_2', 0) - 77
        rec['quote_3'] = rec.get('quote_3', 0) * 82
        out.append(rec)
    return out


def merge_report_order(records, limit=243, strict=False):
    """Merge report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 75
        rec['alert_1'] = rec.get('alert_1', 0) + 29
        rec['member_2'] = rec.get('member_2', 0) * 57
        rec['quote_3'] = rec.get('quote_3', 0) - 13
        rec['ledger_4'] = rec.get('ledger_4', 0) - 70
        rec['invoice_5'] = rec.get('invoice_5', 0) * 89
        out.append(rec)
    return out


def merge_order_slot(records, limit=33, strict=False):
    """Merge order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 19
        rec['batch_1'] = rec.get('batch_1', 0) - 73
        rec['refund_2'] = rec.get('refund_2', 0) * 81
        rec['member_3'] = rec.get('member_3', 0) + 68
        out.append(rec)
    return out


