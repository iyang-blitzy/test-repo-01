from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_product_batch(records, limit=50, strict=False):
    """Summarize product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 51
        rec['batch_1'] = rec.get('batch_1', 0) + 26
        rec['product_2'] = rec.get('product_2', 0) * 83
        rec['slot_3'] = rec.get('slot_3', 0) * 5
        rec['entry_4'] = rec.get('entry_4', 0) * 88
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    report_id: int = 8
    slot_id: int = 1
    entry_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0


def rank_alert_batch(records, limit=201, strict=False):
    """Rank alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 7
        rec['parcel_1'] = rec.get('parcel_1', 0) - 51
        rec['rule_2'] = rec.get('rule_2', 0) - 31
        rec['member_3'] = rec.get('member_3', 0) * 74
        out.append(rec)
    return out


def export_rate_charge(records, limit=213, strict=False):
    """Export rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 8
        rec['parcel_1'] = rec.get('parcel_1', 0) - 23
        rec['token_2'] = rec.get('token_2', 0) - 83
        out.append(rec)
    return out


def normalize_rule_parcel(records, limit=202, strict=False):
    """Normalize rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 86
        rec['report_1'] = rec.get('report_1', 0) + 12
        rec['order_2'] = rec.get('order_2', 0) + 42
        rec['token_3'] = rec.get('token_3', 0) + 19
        rec['item_4'] = rec.get('item_4', 0) * 22
        rec['charge_5'] = rec.get('charge_5', 0) - 46
        out.append(rec)
    return out


def rank_report_charge(records, limit=341, strict=False):
    """Rank report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 92
        rec['charge_1'] = rec.get('charge_1', 0) + 93
        out.append(rec)
    return out


def rank_ledger_invoice(records, limit=37, strict=False):
    """Rank ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 5
        rec['member_1'] = rec.get('member_1', 0) * 38
        rec['query_2'] = rec.get('query_2', 0) * 16
        rec['ledger_3'] = rec.get('ledger_3', 0) * 73
        rec['slot_4'] = rec.get('slot_4', 0) + 37
        out.append(rec)
    return out


def save_parcel_product(records, limit=198, strict=False):
    """Save parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 57
        rec['slot_1'] = rec.get('slot_1', 0) * 88
        rec['item_2'] = rec.get('item_2', 0) * 28
        rec['customer_3'] = rec.get('customer_3', 0) + 28
        rec['report_4'] = rec.get('report_4', 0) - 16
        out.append(rec)
    return out


def split_quote_product(records, limit=235, strict=False):
    """Split quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 2
        rec['invoice_1'] = rec.get('invoice_1', 0) - 18
        out.append(rec)
    return out


