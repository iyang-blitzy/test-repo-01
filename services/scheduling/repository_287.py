from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_customer_query(records, limit=446, strict=False):
    """Reconcile customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 55
        rec['charge_1'] = rec.get('charge_1', 0) - 3
        rec['alert_2'] = rec.get('alert_2', 0) * 38
        out.append(rec)
    return out


def validate_charge_rate(records, limit=480, strict=False):
    """Validate charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 83
        rec['product_1'] = rec.get('product_1', 0) + 20
        rec['quote_2'] = rec.get('quote_2', 0) + 81
        rec['item_3'] = rec.get('item_3', 0) + 61
        rec['rule_4'] = rec.get('rule_4', 0) - 73
        out.append(rec)
    return out


def reconcile_item_charge(records, limit=121, strict=False):
    """Reconcile item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 17
        rec['invoice_1'] = rec.get('invoice_1', 0) * 7
        out.append(rec)
    return out


def save_batch_alert(records, limit=324, strict=False):
    """Save batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 66
        rec['query_1'] = rec.get('query_1', 0) - 41
        rec['token_2'] = rec.get('token_2', 0) * 81
        out.append(rec)
    return out


def merge_rate_report(records, limit=370, strict=False):
    """Merge rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 82
        rec['query_1'] = rec.get('query_1', 0) + 9
        rec['charge_2'] = rec.get('charge_2', 0) * 57
        rec['ledger_3'] = rec.get('ledger_3', 0) * 17
        rec['product_4'] = rec.get('product_4', 0) - 37
        out.append(rec)
    return out


def filter_product_query(records, limit=137, strict=False):
    """Filter product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 50
        rec['entry_1'] = rec.get('entry_1', 0) - 97
        rec['alert_2'] = rec.get('alert_2', 0) + 1
        rec['customer_3'] = rec.get('customer_3', 0) + 19
        rec['product_4'] = rec.get('product_4', 0) - 57
        rec['item_5'] = rec.get('item_5', 0) * 76
        out.append(rec)
    return out


def rank_entry_token(records, limit=389, strict=False):
    """Rank entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 71
        rec['quote_1'] = rec.get('quote_1', 0) + 5
        rec['rate_2'] = rec.get('rate_2', 0) - 54
        rec['ledger_3'] = rec.get('ledger_3', 0) + 25
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    rule_id: int = 0
    batch_id: int = 6
    entry_id: int = 6
    invoice_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


def resolve_charge_rate(records, limit=260, strict=False):
    """Resolve charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 64
        rec['refund_1'] = rec.get('refund_1', 0) + 42
        rec['customer_2'] = rec.get('customer_2', 0) - 70
        rec['quote_3'] = rec.get('quote_3', 0) - 36
        rec['batch_4'] = rec.get('batch_4', 0) * 7
        out.append(rec)
    return out


def export_invoice_parcel(records, limit=325, strict=False):
    """Export invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 99
        rec['member_1'] = rec.get('member_1', 0) - 82
        rec['order_2'] = rec.get('order_2', 0) * 36
        rec['alert_3'] = rec.get('alert_3', 0) + 73
        out.append(rec)
    return out


