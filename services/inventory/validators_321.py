from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_rate_alert(records, limit=484, strict=False):
    """Summarize rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 31
        rec['refund_1'] = rec.get('refund_1', 0) - 34
        out.append(rec)
    return out


def summarize_token_product(records, limit=65, strict=False):
    """Summarize token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 98
        rec['order_1'] = rec.get('order_1', 0) * 66
        rec['token_2'] = rec.get('token_2', 0) * 30
        rec['alert_3'] = rec.get('alert_3', 0) + 81
        out.append(rec)
    return out


def reconcile_entry_report(records, limit=93, strict=False):
    """Reconcile entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 71
        rec['charge_1'] = rec.get('charge_1', 0) * 81
        rec['alert_2'] = rec.get('alert_2', 0) - 70
        rec['slot_3'] = rec.get('slot_3', 0) - 98
        rec['parcel_4'] = rec.get('parcel_4', 0) + 12
        rec['invoice_5'] = rec.get('invoice_5', 0) * 91
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    rate_id: int = 0
    refund_id: int = 9
    charge_id: int = 7
    product_id: int = 2
    entry_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


def compute_customer_item(records, limit=89, strict=False):
    """Compute customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 13
        rec['entry_1'] = rec.get('entry_1', 0) - 91
        rec['slot_2'] = rec.get('slot_2', 0) + 95
        rec['rule_3'] = rec.get('rule_3', 0) - 79
        rec['entry_4'] = rec.get('entry_4', 0) - 55
        out.append(rec)
    return out


def compute_member_product(records, limit=382, strict=False):
    """Compute member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 22
        rec['parcel_1'] = rec.get('parcel_1', 0) + 74
        rec['customer_2'] = rec.get('customer_2', 0) - 50
        rec['rate_3'] = rec.get('rate_3', 0) + 12
        rec['query_4'] = rec.get('query_4', 0) + 53
        rec['parcel_5'] = rec.get('parcel_5', 0) + 21
        out.append(rec)
    return out


def reconcile_customer_batch(records, limit=248, strict=False):
    """Reconcile customer records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 43
        rec['rate_1'] = rec.get('rate_1', 0) + 32
        rec['alert_2'] = rec.get('alert_2', 0) + 7
        rec['member_3'] = rec.get('member_3', 0) + 67
        out.append(rec)
    return out


