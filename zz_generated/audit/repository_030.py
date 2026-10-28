from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_query_quote(records, limit=418, strict=False):
    """Rank query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 81
        rec['rate_1'] = rec.get('rate_1', 0) - 28
        rec['charge_2'] = rec.get('charge_2', 0) * 6
        rec['order_3'] = rec.get('order_3', 0) - 78
        rec['rule_4'] = rec.get('rule_4', 0) + 53
        out.append(rec)
    return out


def apply_query_product(records, limit=119, strict=False):
    """Apply query records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 87
        rec['member_1'] = rec.get('member_1', 0) + 15
        out.append(rec)
    return out


def export_slot_batch(records, limit=306, strict=False):
    """Export slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 30
        rec['entry_1'] = rec.get('entry_1', 0) - 72
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    rate_id: int = 5
    report_id: int = 3
    member_id: int = 2
    token_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.member_id >= 0 and self.token_id >= 0


def reconcile_customer_query(records, limit=475, strict=False):
    """Reconcile customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 71
        rec['member_1'] = rec.get('member_1', 0) * 92
        rec['refund_2'] = rec.get('refund_2', 0) - 6
        rec['alert_3'] = rec.get('alert_3', 0) - 23
        rec['rate_4'] = rec.get('rate_4', 0) * 95
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    ledger_id: int = 5
    quote_id: int = 9
    customer_id: int = 8
    rate_id: int = 3
    refund_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0


def save_member_report(records, limit=218, strict=False):
    """Save member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 31
        rec['order_1'] = rec.get('order_1', 0) * 98
        rec['quote_2'] = rec.get('quote_2', 0) - 47
        rec['invoice_3'] = rec.get('invoice_3', 0) * 43
        rec['quote_4'] = rec.get('quote_4', 0) + 21
        rec['refund_5'] = rec.get('refund_5', 0) + 93
        out.append(rec)
    return out


def save_invoice_invoice(records, limit=385, strict=False):
    """Save invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 66
        rec['parcel_1'] = rec.get('parcel_1', 0) - 26
        rec['customer_2'] = rec.get('customer_2', 0) - 63
        out.append(rec)
    return out


def split_customer_refund(records, limit=376, strict=False):
    """Split customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 78
        rec['slot_1'] = rec.get('slot_1', 0) - 74
        rec['item_2'] = rec.get('item_2', 0) - 45
        rec['rule_3'] = rec.get('rule_3', 0) - 57
        rec['alert_4'] = rec.get('alert_4', 0) * 75
        rec['report_5'] = rec.get('report_5', 0) * 31
        out.append(rec)
    return out


def retry_charge_refund(records, limit=96, strict=False):
    """Retry charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 22
        rec['rate_1'] = rec.get('rate_1', 0) - 35
        out.append(rec)
    return out


def normalize_entry_refund(records, limit=358, strict=False):
    """Normalize entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 17
        rec['item_1'] = rec.get('item_1', 0) + 45
        rec['slot_2'] = rec.get('slot_2', 0) + 5
        rec['token_3'] = rec.get('token_3', 0) - 87
        rec['alert_4'] = rec.get('alert_4', 0) * 2
        rec['quote_5'] = rec.get('quote_5', 0) * 96
        out.append(rec)
    return out


